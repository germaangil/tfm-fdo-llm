"""
evallib.py
==========

Utilidades de evaluacion para el benchmark del TFM: ejecucion aislada del codigo
generado por un LLM y comparacion fichero-a-fichero del output producido contra
el output esperado, con tolerancia numerica y soporte multiformato
(CSV, JSON/GeoJSON, Parquet, NetCDF, Zarr, GeoTIFF, Shapefile).

Importable desde los notebooks de evaluacion (Google Colab).
"""

from __future__ import annotations

import json
import math
import re
import shutil
import subprocess
import sys
import tempfile
from pathlib import Path

NUM_TOL = 1e-4  # tolerancia relativa/absoluta para comparaciones numericas


# ---------------------------------------------------------------------------
# Extraccion del codigo de la respuesta del LLM
# ---------------------------------------------------------------------------

def extract_code(text: str) -> str:
    """Extrae el bloque de codigo Python de la respuesta del modelo."""
    if text is None:
        return ""
    for fence in ("```python", "```py", "```"):
        if fence in text:
            after = text.split(fence, 1)[1]
            return after.split("```", 1)[0].strip()
    return text.strip()


# ---------------------------------------------------------------------------
# Comparadores por formato
# ---------------------------------------------------------------------------

def _cmp_dataframe(a, b) -> bool:
    import numpy as np
    import pandas as pd
    if list(a.columns) != list(b.columns):
        return False
    if a.shape != b.shape:
        return False
    # ordenar filas para tolerar diferencias de orden
    try:
        a = a.sort_values(list(a.columns)).reset_index(drop=True)
        b = b.sort_values(list(b.columns)).reset_index(drop=True)
    except Exception:
        a = a.reset_index(drop=True); b = b.reset_index(drop=True)
    for col in a.columns:
        sa, sb = a[col], b[col]
        if pd.api.types.is_numeric_dtype(sa) and pd.api.types.is_numeric_dtype(sb):
            if not np.allclose(sa.to_numpy(dtype="float64"),
                               sb.to_numpy(dtype="float64"),
                               rtol=NUM_TOL, atol=NUM_TOL, equal_nan=True):
                return False
        else:
            if not (sa.astype(str).fillna("") == sb.astype(str).fillna("")).all():
                return False
    return True


def _cmp_csv(exp: Path, prod: Path) -> bool:
    import pandas as pd
    return _cmp_dataframe(pd.read_csv(exp), pd.read_csv(prod))


def _cmp_parquet(exp: Path, prod: Path) -> bool:
    import pandas as pd
    return _cmp_dataframe(pd.read_parquet(exp), pd.read_parquet(prod))


def _cmp_excel(exp: Path, prod: Path) -> bool:
    import pandas as pd
    return _cmp_dataframe(pd.read_excel(exp), pd.read_excel(prod))


def _json_close(a, b) -> bool:
    if isinstance(a, dict) and isinstance(b, dict):
        if set(a) != set(b):
            return False
        return all(_json_close(a[k], b[k]) for k in a)
    if isinstance(a, list) and isinstance(b, list):
        return len(a) == len(b) and all(_json_close(x, y) for x, y in zip(a, b))
    if isinstance(a, (int, float)) and isinstance(b, (int, float)):
        return math.isclose(float(a), float(b), rel_tol=NUM_TOL, abs_tol=NUM_TOL)
    return a == b


def _cmp_json(exp: Path, prod: Path) -> bool:
    a = json.load(open(exp, encoding="utf-8"))
    b = json.load(open(prod, encoding="utf-8"))
    return _json_close(a, b)


def _cmp_geojson(exp: Path, prod: Path) -> bool:
    import geopandas as gpd
    ga = gpd.read_file(exp).to_crs("EPSG:4326")
    gb = gpd.read_file(prod).to_crs("EPSG:4326")
    if list(ga.columns) != list(gb.columns) or ga.shape != gb.shape:
        return False
    # atributos no geometricos
    attrs = [c for c in ga.columns if c != ga.geometry.name]
    if attrs:
        if not _cmp_dataframe(ga[attrs].reset_index(drop=True),
                              gb[attrs].reset_index(drop=True)):
            return False
    # geometrias (con tolerancia)
    return all(g1.equals_exact(g2, tolerance=1e-6) or g1.equals(g2)
               for g1, g2 in zip(ga.geometry, gb.geometry))


def _cmp_netcdf(exp: Path, prod: Path) -> bool:
    import xarray as xr
    a = xr.open_dataset(exp); b = xr.open_dataset(prod)
    try:
        xr.testing.assert_allclose(a, b, rtol=NUM_TOL, atol=NUM_TOL)
        return True
    except AssertionError:
        return False
    finally:
        a.close(); b.close()


def _cmp_zarr(exp: Path, prod: Path) -> bool:
    import xarray as xr
    a = xr.open_zarr(exp); b = xr.open_zarr(prod)
    try:
        xr.testing.assert_allclose(a, b, rtol=NUM_TOL, atol=NUM_TOL)
        return True
    except AssertionError:
        return False
    finally:
        a.close(); b.close()


def _cmp_geotiff(exp: Path, prod: Path) -> bool:
    import numpy as np
    import rioxarray  # noqa: F401
    import xarray as xr
    a = xr.open_dataarray(exp, engine="rasterio")
    b = xr.open_dataarray(prod, engine="rasterio")
    try:
        if a.shape != b.shape:
            return False
        if str(a.rio.crs) != str(b.rio.crs):
            return False
        return bool(np.allclose(a.to_numpy().astype("float64"),
                                b.to_numpy().astype("float64"),
                                rtol=NUM_TOL, atol=NUM_TOL, equal_nan=True))
    finally:
        a.close(); b.close()


_COMPARATORS = {
    ".csv": _cmp_csv, ".tsv": _cmp_csv, ".parquet": _cmp_parquet,
    ".xlsx": _cmp_excel, ".xls": _cmp_excel,
    ".json": _cmp_json, ".geojson": _cmp_geojson,
    ".nc": _cmp_netcdf, ".tif": _cmp_geotiff, ".tiff": _cmp_geotiff,
}


def compare_outputs(expected: Path, produced: Path) -> bool:
    """Compara dos ficheros de output segun su formato. Devuelve True si
    coinciden (con tolerancia numerica)."""
    expected, produced = Path(expected), Path(produced)
    if not produced.exists():
        return False
    suffix = expected.suffix.lower()
    is_zarr = suffix == ".zarr" or (expected.is_dir() and (expected / "zarr.json").exists())
    if is_zarr:
        return _cmp_zarr(expected, produced)
    comparator = _COMPARATORS.get(suffix)
    if comparator is None:
        # fallback binario
        return expected.read_bytes() == produced.read_bytes()
    return comparator(expected, produced)


# ---------------------------------------------------------------------------
# Ejecucion aislada del codigo generado
# ---------------------------------------------------------------------------

def run_generated_code(code: str, input_paths, expected_output_path, base_dir,
                       timeout: int = 120):
    """Ejecuta `code` en un directorio temporal con copias de los inputs y el
    nombre de output esperado. Devuelve (verdict, produced_path_or_None, error).

    verdict in {'success', 'wrong_output', 'exec_error'}
    """
    base_dir = Path(base_dir)
    expected = Path(expected_output_path)
    if not expected.exists() and not expected.is_absolute():
        expected = base_dir / expected
    out_name = expected.name

    with tempfile.TemporaryDirectory(ignore_cleanup_errors=True) as tmp:
        tmp = Path(tmp)
        # copiar inputs con su nombre de fichero (resolucion robusta: usa la ruta tal
        # cual si ya existe; si no, la une a base_dir -> evita duplicar la base)
        for ip in input_paths:
            ip = Path(ip)
            src = ip if ip.exists() else base_dir / ip
            dst = tmp / src.name
            if src.is_dir():
                shutil.copytree(src, dst)
            else:
                shutil.copy2(src, dst)
        script = tmp / "_gen.py"
        script.write_text(code, encoding="utf-8")
        try:
            proc = subprocess.run([sys.executable, str(script)], cwd=str(tmp),
                                  capture_output=True, text=True, timeout=timeout)
        except subprocess.TimeoutExpired:
            return "exec_error", None, "timeout"
        if proc.returncode != 0:
            return "exec_error", None, (proc.stderr or proc.stdout)[-1500:]

        produced = tmp / out_name
        if not produced.exists():
            # buscar cualquier fichero nuevo con el sufijo esperado
            cands = [p for p in tmp.iterdir() if p.name not in
                     {ip2.name for ip2 in [Path(x) for x in input_paths]} | {"_gen.py"}]
            if not cands:
                return "exec_error", None, f"output '{out_name}' not produced"
            produced = cands[0]
        try:
            ok = compare_outputs(expected, produced)
        except Exception as exc:  # noqa: BLE001
            return "wrong_output", str(produced), f"compare error: {exc}"
        return ("success" if ok else "wrong_output"), str(produced), ""


__all__ = ["extract_code", "compare_outputs", "run_generated_code", "NUM_TOL"]

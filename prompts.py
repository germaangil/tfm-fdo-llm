"""
prompts.py
==========

Plantillas de prompt y construccion del contexto para el benchmark del TFM
(LLMs + FAIR Digital Objects).

El experimento compara una rejilla 2x2 para cada tarea del corpus:

                |   DO (datos en crudo)   |   FDO (datos + RO-Crate)
    ------------+-------------------------+--------------------------
    prompt base |   (base,  DO)           |   (base,  FDO)
    prompt det. |   (detail, DO)          |   (detail, FDO)

Idea clave (confirmada con el usuario):
  - En AMBAS condiciones (DO y FDO) el LLM ve un *preview* de los datos de
    entrada y de salida en crudo, porque tiene que inferir el codigo de
    transformacion a partir de ellos.
  - El FDO ANADE, encima de ese preview, la metadata FAIR encapsulada en
    RO-Crate (ro-crate-metadata.json): PID, descripciones, variableMeasured,
    encodingFormat, procedencia (CreateAction), etc.
  - El codigo que se pide generar es identico en las dos ramas; lo unico que
    cambia es la capa de metadata -> asi se aisla el efecto de los FDO.

Este modulo es importable tanto desde la ingesta local (CPU) como desde los
notebooks de evaluacion (Google Colab, GPU). Las dependencias pesadas
(xarray, geopandas, rasterio...) se importan de forma perezosa y solo cuando el
formato concreto lo requiere; si faltan, el preview degrada con elegancia.
"""

from __future__ import annotations

import json
import os
from pathlib import Path

# Limites de preview pensados para LLMs pequenos (no agotar la ventana de contexto)
MAX_PREVIEW_ROWS = 15
MAX_PREVIEW_CHARS = 2500


# ---------------------------------------------------------------------------
# 1. PLANTILLAS DE PROMPT
# ---------------------------------------------------------------------------

# IMPORTANTE (diseno del experimento): NINGUNA de las dos plantillas contiene
# informacion especifica de la tarea (descripcion, dominio, categoria, unidades).
# Esa semantica vive UNICAMENTE en el FDO (build_fdo_context). Asi:
#   - el eje del prompt (base vs detallado) mide solo el ESTILO/EXPLICITUD de la
#     instruccion, no el conocimiento de la tarea;
#   - el eje DO vs FDO AISLA el efecto de la metadata FAIR (que es donde vive la
#     descripcion de la tarea, el dominio, las unidades y la procedencia).
# En la rama DO el modelo debe INFERIR la transformacion observando input y output.

# Prompt BASE: instruccion minima.
PROMPT_BASE = """Write a Python script that reads the input file(s) in the current
directory and writes the output file, transforming the input into the output
shown below. Use exactly the file names shown. Return only Python code.

{context}
"""

# Prompt DETALLADO: instruccion generica mas explicita (reglas de calidad de
# codigo), pero SIN ninguna informacion especifica de la tarea.
PROMPT_DETAILED = """You are an expert Python data engineer.

You are given one or more INPUT data files and the corresponding EXPECTED OUTPUT
data file. Write a complete Python script that reads the input file(s) from the
current working directory and writes the output file so that it reproduces the
expected output exactly.

Rules:
1. Use the appropriate scientific Python library for each format (pandas, numpy,
   json, xarray, geopandas, rioxarray/rasterio, zarr, pyarrow, openpyxl).
2. Read inputs and write the output using EXACTLY the file names shown below.
3. Preserve column names, dtypes, ordering and the output file format.
4. Hardcoding the output values is strictly forbidden: derive the output from
   the input via an actual transformation.
5. Return ONLY a single Python code block. No explanations.

{context}
"""


# ---------------------------------------------------------------------------
# 2. PREVIEW DE FICHEROS (multiformato, degradacion elegante)
# ---------------------------------------------------------------------------

def _truncate(text: str, max_chars: int = MAX_PREVIEW_CHARS) -> str:
    if text is None:
        return ""
    if len(text) <= max_chars:
        return text
    return text[:max_chars] + "\n... [truncated]"


def preview_file(path, max_rows: int = MAX_PREVIEW_ROWS,
                 max_chars: int = MAX_PREVIEW_CHARS) -> str:
    """Devuelve una representacion textual compacta del contenido de `path`.

    Soporta CSV/TSV, JSON/GeoJSON, Parquet, NetCDF (.nc), Zarr (.zarr),
    GeoTIFF (.tif/.tiff) y Shapefile (.shp). Si la libreria necesaria no esta
    instalada, degrada a un resumen minimo (nombre, tamano) sin fallar.
    """
    path = Path(path)
    name = path.name
    suffix = path.suffix.lower()

    try:
        size = (sum(f.stat().st_size for f in path.rglob("*") if f.is_file())
                if path.is_dir() else path.stat().st_size)
    except OSError:
        size = -1

    header = f"# File: {name}  ({suffix or 'dir'}, {size} bytes)"

    try:
        if suffix in (".shx", ".dbf", ".prj", ".cpg"):
            # ficheros auxiliares del shapefile: no se previsualiza el binario
            body = f"(shapefile sidecar for the .shp; read the shapefile via its .shp file)"

        elif suffix in (".csv", ".tsv"):
            import pandas as pd
            sep = "\t" if suffix == ".tsv" else ","
            df = pd.read_csv(path, sep=sep)
            body = (f"shape={df.shape}, columns={list(df.columns)}\n"
                    f"{df.head(max_rows).to_csv(index=False)}")

        elif suffix == ".parquet":
            import pandas as pd
            df = pd.read_parquet(path)
            body = (f"shape={df.shape}, columns={list(df.columns)}\n"
                    f"{df.head(max_rows).to_csv(index=False)}")

        elif suffix in (".xlsx", ".xls"):
            import pandas as pd
            df = pd.read_excel(path)
            body = (f"shape={df.shape}, columns={list(df.columns)}\n"
                    f"{df.head(max_rows).to_csv(index=False)}")

        elif suffix in (".json", ".geojson"):
            with open(path, "r", encoding="utf-8") as fh:
                obj = json.load(fh)
            body = json.dumps(obj, ensure_ascii=False, indent=2)

        elif suffix == ".nc":
            import xarray as xr
            with xr.open_dataset(path) as ds:
                body = repr(ds)

        elif suffix == ".zarr" or (path.is_dir() and (path / "zarr.json").exists()):
            import xarray as xr
            ds = xr.open_zarr(path)
            body = repr(ds)

        elif suffix in (".tif", ".tiff"):
            import rioxarray  # noqa: F401
            import xarray as xr
            da = xr.open_dataarray(path, engine="rasterio")
            body = (f"GeoTIFF dims={dict(da.sizes)}, dtype={da.dtype}\n"
                    f"crs={da.rio.crs}\nbounds={da.rio.bounds()}")

        elif suffix == ".shp":
            import geopandas as gpd
            gdf = gpd.read_file(path)
            body = (f"shape={gdf.shape}, columns={list(gdf.columns)}, "
                    f"crs={gdf.crs}\n{gdf.head(max_rows).to_string()}")

        else:
            # fallback generico: intentar leer como texto
            with open(path, "r", encoding="utf-8", errors="replace") as fh:
                body = fh.read()
    except Exception as exc:  # noqa: BLE001 - degradacion controlada
        body = f"[preview unavailable: {type(exc).__name__}: {exc}]"

    return header + "\n" + _truncate(body, max_chars)


# ---------------------------------------------------------------------------
# 3. RESOLUCION DE RUTAS DEL CORPUS
# ---------------------------------------------------------------------------

def _resolve(base_dir, rel_or_abs) -> Path:
    """Resuelve una ruta del catalogo respecto a `base_dir`.

    El catalogo guarda rutas relativas a la raiz del corpus; toleramos tambien
    rutas absolutas antiguas tomando solo su nombre de fichero.
    """
    base_dir = Path(base_dir)
    p = Path(rel_or_abs)
    if p.is_absolute() or rel_or_abs.startswith("/content"):
        # ruta absoluta (posible legado de Colab): reanclar por nombre
        candidate = base_dir / p.name
        for sub in ("inputs", "outputs"):
            alt = base_dir / sub / p.name
            if alt.exists():
                return alt
        return candidate
    return base_dir / p


def _input_paths(task) -> list:
    """Devuelve la lista de rutas de input, soportando esquema nuevo
    (`input_file_paths`: lista) y antiguo (`input_file_path`: str)."""
    if "input_file_paths" in task:
        return list(task["input_file_paths"])
    return [task["input_file_path"]]


# ---------------------------------------------------------------------------
# 4. CONSTRUCCION DEL CONTEXTO (DO / FDO)
# ---------------------------------------------------------------------------

def build_do_context(task, base_dir) -> str:
    """Contexto DO: solo los datos en crudo (preview de inputs + output)."""
    parts = ["=== INPUT DATA (raw) ==="]
    for rel in _input_paths(task):
        parts.append(preview_file(_resolve(base_dir, rel)))
    parts.append("\n=== EXPECTED OUTPUT DATA (raw) ===")
    parts.append(preview_file(_resolve(base_dir, task["expected_output_file_path"])))
    return "\n".join(parts)


def _as_type(entity) -> list:
    t = entity.get("@type", [])
    return t if isinstance(t, list) else [t]


def _strval(entities, val):
    """Convierte un valor RO-Crate (str, referencia {'@id':...} o lista) en
    texto legible, resolviendo referencias a su `name`/identificador."""
    if val is None:
        return None
    if isinstance(val, str):
        return val
    if isinstance(val, dict) and "@id" in val:
        ent = entities.get(val["@id"])
        if ent is None:
            return val["@id"]            # p.ej. una URL (licencia) sin entidad propia
        return ent.get("name") or ent.get("@id")
    if isinstance(val, list):
        return ", ".join(filter(None, (_strval(entities, v) for v in val)))
    return str(val)


def _creator_str(entities, val) -> str:
    ent = entities.get(val["@id"]) if isinstance(val, dict) and "@id" in val else None
    if not ent:
        return _strval(entities, val) or ""
    name = ent.get("name", ent.get("@id", ""))
    aff = ent.get("affiliation")
    return f"{name} ({aff})" if aff else name


def _clean_ro_metadata(ro_dir: Path) -> str:
    """Extrae del RO-Crate la metadata FAIR *esencial* en un bloque compacto y
    fiel, descartando el plumbing de serializacion JSON-LD (@context, la entidad
    auto-descriptora `ro-crate-metadata.json`, anclas @id internas, rutas, etc.).

    Mantiene los campos imprescindibles de un FDO: identificador persistente
    (PID), tipo, licencia, descripcion, autoria, formato (encodingFormat),
    variables, esquema, contexto cientifico y procedencia (CreateAction)."""
    meta = Path(ro_dir) / "ro-crate-metadata.json"
    if not meta.exists():
        return f"[FDO metadata not found at {ro_dir}]"
    try:
        graph = json.load(open(meta, "r", encoding="utf-8")).get("@graph", [])
    except Exception as exc:  # noqa: BLE001
        return f"[FDO metadata unreadable: {exc}]"

    ents = {e.get("@id"): e for e in graph}
    descriptor = ents.get("ro-crate-metadata.json", {})
    root_id = (descriptor.get("about") or {}).get("@id", "./")
    root = ents.get(root_id, ents.get("./", {}))

    L = ["conformsTo: RO-Crate 1.1 (FAIR Digital Object / Research Object)"]
    if root.get("identifier"):
        L.append(f"identifier (PID): {_strval(ents, root['identifier'])}")
    if root.get("license"):
        L.append(f"license: {_strval(ents, root['license'])}")
    if root.get("name"):
        L.append(f"name: {root['name']}")
    if root.get("description"):
        L.append(f"description: {root['description']}")
    if root.get("creator"):
        L.append(f"creator: {_creator_str(ents, root['creator'])}")
    if root.get("keywords"):
        kw = root["keywords"]
        kw = [k for k in (kw if isinstance(kw, list) else [kw]) if k]
        if kw:
            L.append(f"keywords: {', '.join(kw)}")

    sci = ents.get("#scientific-context", {})
    if sci.get("name"):
        L.append(f"scientific context: {sci['name']}")
    if sci.get("description"):
        L.append(f"domain metadata: {sci['description']}")

    # ficheros de datos del FDO (excluye root y descriptor)
    skip = {root_id, "ro-crate-metadata.json"}
    for e in graph:
        eid = e.get("@id", "")
        # entidades de contexto/procedencia usan @id con '#' -> no son ficheros de datos
        if eid in skip or eid.startswith("#") or not ({"File", "Dataset"} & set(_as_type(e))):
            continue
        L.append(f"file: {e.get('name', e.get('@id'))}")
        if e.get("encodingFormat"):
            L.append(f"  encodingFormat: {e['encodingFormat']}")
        if e.get("contentSize") is not None:
            L.append(f"  contentSize: {e['contentSize']} bytes")
        vm = e.get("variableMeasured") or e.get("columnNames")
        if vm:
            L.append(f"  variables: {', '.join(map(str, vm))}")
        if e.get("rowCount") is not None and e.get("columnCount") is not None:
            L.append(f"  shape: {e['rowCount']} rows x {e['columnCount']} cols")
        if e.get("numericColumns"):
            L.append(f"  numericColumns: {', '.join(e['numericColumns'])}")
        if e.get("categoricalColumns"):
            L.append(f"  categoricalColumns: {', '.join(e['categoricalColumns'])}")
        if e.get("hasMissingValues") is not None:
            L.append(f"  hasMissingValues: {e['hasMissingValues']}")

    # procedencia (R1.2 FAIR): como se obtuvo el output a partir del input
    for e in graph:
        if "CreateAction" in _as_type(e):
            obj = _strval(ents, e.get("object"))
            res = _strval(ents, e.get("result"))
            instr = _strval(ents, e.get("instrument"))
            prov = "provenance (CreateAction):"
            if obj:
                prov += f" input={obj};"
            if res:
                prov += f" output={res};"
            if instr:
                prov += f" instrument={instr}"
            L.append(prov)

    return "\n".join(L)


def build_fdo_context(task, base_dir) -> str:
    """Contexto FDO: el mismo preview de datos en crudo MAS la metadata FAIR
    *esencial* (extraida y depurada del RO-Crate) de los FDO de input y output."""
    base_dir = Path(base_dir)
    parts = [build_do_context(task, base_dir)]
    parts.append("\n=== INPUT FDO (FAIR metadata) ===")
    if task.get("input_ro_path"):
        parts.append(_truncate(_clean_ro_metadata(base_dir / task["input_ro_path"])))
    parts.append("\n=== OUTPUT FDO (FAIR metadata) ===")
    if task.get("output_ro_path"):
        parts.append(_truncate(_clean_ro_metadata(base_dir / task["output_ro_path"])))
    return "\n".join(parts)


# ---------------------------------------------------------------------------
# 5. ENSAMBLADO FINAL DEL PROMPT
# ---------------------------------------------------------------------------

GRID = [("base", "DO"), ("base", "FDO"), ("detailed", "DO"), ("detailed", "FDO")]


def assemble_prompt(task, prompt_type: str, data_type: str, base_dir) -> str:
    """Construye el prompt final para una celda de la rejilla 2x2.

    prompt_type: "base" | "detailed"
    data_type:   "DO"   | "FDO"
    """
    if data_type == "DO":
        context = build_do_context(task, base_dir)
    elif data_type == "FDO":
        context = build_fdo_context(task, base_dir)
    else:
        raise ValueError(f"data_type invalido: {data_type!r}")

    # Ninguna plantilla lleva info especifica de la tarea: solo el contexto
    # (DO = datos en crudo; FDO = datos + metadata FAIR que ya incluye la
    # descripcion de la tarea, dominio, unidades y procedencia).
    if prompt_type == "base":
        return PROMPT_BASE.format(context=context)
    elif prompt_type == "detailed":
        return PROMPT_DETAILED.format(context=context)
    raise ValueError(f"prompt_type invalido: {prompt_type!r}")


__all__ = [
    "PROMPT_BASE", "PROMPT_DETAILED", "GRID",
    "preview_file", "build_do_context", "build_fdo_context", "assemble_prompt",
]

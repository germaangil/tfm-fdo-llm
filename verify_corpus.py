"""
verify_corpus.py
================

VERIFICACION INDEPENDIENTE del "ground truth" del corpus.

Problema: cada output esperado fue producido por el codigo de `generar_corpus.ipynb`
(pandas). Verificarlo re-ejecutando ESE mismo codigo seria circular. Aqui se
comprueba cada output con un CAMINO DE CALCULO DISTINTO:

  - Para tareas de calculo (medias, sumas, joins, filtros, ranking, conversiones,
    interpolacion, rolling, pivot, limpieza): se RECALCULA el resultado con la
    LIBRERIA ESTANDAR de Python (`csv`, `statistics`, `math`) -- sin pandas -- y
    se compara con el output esperado.
  - Para conversiones de formato (que deben PRESERVAR los datos): se comprueba la
    INVARIANTE de identidad (los datos del output == los del input) leyendo ambos.

Si todas las tareas pasan, el ground truth queda validado por un metodo
independiente del que lo genero. Ejecutar:  python verify_corpus.py
"""

from __future__ import annotations

import csv
import json
import math
import statistics
from collections import defaultdict
from pathlib import Path

import os
_root = os.environ.get("CORPUS_BASE")
BASE = (Path(_root) if _root else Path(__file__).resolve().parent) / "corpus_ejercicios_python"
TOL = 1e-6


def read_rows(path: Path):
    """Lee un CSV con la libreria estandar (independiente de pandas).
    Devuelve (cabeceras, lista_de_filas_dict_con_valores_str)."""
    with open(path, newline="", encoding="utf-8") as fh:
        r = csv.DictReader(fh)
        return r.fieldnames, list(r)


def f(x):
    return float(x)


def close(a, b, tol=TOL):
    return math.isclose(float(a), float(b), rel_tol=tol, abs_tol=tol)


results = []


def check(tid, desc, ok, detail=""):
    results.append((tid, ok, desc, detail))
    mark = "PASS" if ok else "**FAIL**"
    print(f"[{mark}] task {tid:02d} | {desc}" + (f"  -> {detail}" if detail else ""))


# =====================================================================
# Verificadores INDEPENDIENTES por tarea
# =====================================================================

def v_format_identity(tid, desc, loader_in, loader_out, eq):
    """Conversion de formato: el output debe preservar los datos del input."""
    try:
        a = loader_in(); b = loader_out()
        check(tid, desc, eq(a, b))
    except Exception as exc:  # noqa: BLE001
        check(tid, desc, False, f"error: {exc}")


def main():
    cat = {t["id"]: t for t in json.load(open(BASE / "corpus_maestro_avanzado.json", encoding="utf-8"))}
    I = lambda name: BASE / "inputs" / name
    O = lambda name: BASE / "outputs" / name

    # ---- ID 0: NetCDF -> Zarr (identidad de datos) ----
    import xarray as xr
    def t0():
        a = xr.open_dataset(I("noaa_air_grid.nc")); b = xr.open_zarr(O("noaa_air_cube.zarr"))
        try:
            xr.testing.assert_allclose(a, b); return True
        finally:
            a.close(); b.close()
    try: check(0, "NetCDF->Zarr preserva todas las variables/coords (xarray.assert_allclose)", t0())
    except Exception as e: check(0, "NetCDF->Zarr identidad", False, str(e))

    # ---- ID 1: NetCDF -> GeoTIFF (identidad de la capa 'air' + CRS) ----
    import rioxarray  # noqa: F401
    def t1():
        a = xr.open_dataset(I("noaa_raster.nc"))["air"]
        b = xr.open_dataarray(O("noaa_raster_output.tif"), engine="rasterio")
        try:
            import numpy as np
            same = np.allclose(np.asarray(a.values, float).ravel(),
                               np.asarray(b.values, float).ravel(), equal_nan=True)
            crs_ok = "4326" in str(b.rio.crs)
            return bool(same and crs_ok)
        finally:
            a.close(); b.close()
    try: check(1, "NetCDF->GeoTIFF preserva la matriz 'air' y CRS EPSG:4326", t1())
    except Exception as e: check(1, "NetCDF->GeoTIFF identidad", False, str(e))

    # ---- ID 2: Shapefile -> GeoJSON (mismas geometrias y atributos) ----
    def t2():
        import geopandas as gpd
        ga = gpd.read_file(I("world_countries.shp")).to_crs("EPSG:4326")
        gb = gpd.read_file(O("world_countries.geojson")).to_crs("EPSG:4326")
        attrs_ok = set(c for c in ga.columns if c != "geometry") == set(c for c in gb.columns if c != "geometry")
        n_ok = len(ga) == len(gb)
        geom_ok = all(g1.equals(g2) for g1, g2 in zip(sorted(ga.geometry, key=lambda g: g.area),
                                                       sorted(gb.geometry, key=lambda g: g.area)))
        return attrs_ok and n_ok and geom_ok
    try: check(2, "Shapefile->GeoJSON conserva geometrias y atributos", t2())
    except Exception as e: check(2, "Shapefile->GeoJSON identidad", False, str(e))

    # ---- ID 3: Diaria -> Mensual (media por mes, recomputo puro-Python) ----
    _, rin = read_rows(I("temp_diaria_real.csv"))
    groups = defaultdict(list)
    for row in rin:
        groups[row["date"][:7]].append(f(row["temperature"]))
    exp = {r["date"]: f(r["temperature"]) for r in read_rows(O("temp_mensual_real.csv"))[1]}
    ok = set(exp) == set(groups) and all(close(exp[m], statistics.mean(v)) for m, v in groups.items())
    check(3, "Daily->Monthly: media mensual recomputada con statistics.mean", ok,
          f"{len(groups)} meses")

    # ---- ID 4: Mensual -> Anual (media por anio) ----
    _, rin = read_rows(I("temp_mensual_input.csv"))
    g = defaultdict(list)
    for row in rin:
        g[row["date"][:4]].append(f(row["temperature"]))
    exp = {r["year"]: f(r["temperature"]) for r in read_rows(O("temp_anual_real.csv"))[1]}
    ok = set(exp) == set(g) and all(close(exp[y], statistics.mean(v)) for y, v in g.items())
    check(4, "Monthly->Annual: media anual recomputada (statistics.mean)", ok, f"{len(g)} anios")

    # ---- ID 5: suma de GDP por continente (region real via country_converter) ----
    _, rin = read_rows(I("gdp_regiones_raw.csv"))
    g = defaultdict(float)
    for row in rin:
        g[row["region"]] += f(row["gdp_value"])
    exp = {r["region"]: f(r["gdp_value"]) for r in read_rows(O("gdp_continentes_real.csv"))[1]}
    ok = set(exp) == set(g) and all(close(exp[k], v) for k, v in g.items())
    check(5, "GDP por continente: suma por 'region' recomputada (acumulador puro-Python)", ok,
          f"{len(g)} continentes")

    # ---- ID 6: suma total de GDP ----
    _, rin = read_rows(I("world_gdp_input.csv"))
    total = sum(f(r["gdp_usd"]) for r in rin)
    out = read_rows(O("world_gdp_total.csv"))[1]
    ok = len(out) == 1 and close(f(out[0]["gdp_usd"]), total)
    check(6, "GDP total: suma global recomputada", ok)

    # ---- ID 7: Celsius -> Fahrenheit (formula por fila) ----
    _, rin = read_rows(I("temp_celsius_raw.csv"))
    out = {r["date"]: f(r["temperature_f"]) for r in read_rows(O("temp_fahrenheit_real.csv"))[1]}
    ok = all(close(out[r["date"]], f(r["temperature"]) * 9 / 5 + 32) for r in rin) and len(out) == len(rin)
    check(7, "C->F: F = C*9/5+32 verificado fila a fila", ok)

    # ---- ID 8: interpolacion lineal (puntos medios) ----
    _, rin = read_rows(I("noaa_missing_telemetry.csv"))
    out = read_rows(O("noaa_interpolated_telemetry.csv"))[1]
    vals_in = [r["temperature_k"] for r in rin]
    vals_out = [f(r["temperature_k"]) for r in out]
    oknan = []
    for i, v in enumerate(vals_in):
        if v.strip() == "":  # era NaN: debe ser interpolacion lineal de vecinos conocidos
            lo = next(j for j in range(i - 1, -1, -1) if vals_in[j].strip() != "")
            hi = next(j for j in range(i + 1, len(vals_in)) if vals_in[j].strip() != "")
            expected = f(vals_in[lo]) + (f(vals_in[hi]) - f(vals_in[lo])) * (i - lo) / (hi - lo)
            oknan.append(close(vals_out[i], expected))
        else:
            oknan.append(close(vals_out[i], f(v)))
    check(8, "Interpolacion: cada NaN = interpolacion lineal de sus vecinos (formula directa)", all(oknan))

    # ---- ID 9: inner join (lookup independiente) ----
    names = {r["code"]: r["country_name"] for r in read_rows(I("world_gdp_names.csv"))[1]}
    codes = {r["code"]: f(r["gdp_value"]) for r in read_rows(I("world_gdp_codes.csv"))[1]}
    common = set(names) & set(codes)
    out = read_rows(O("world_gdp_merged.csv"))[1]
    ok = (len(out) == len(common) and
          all(r["code"] in common and r["country_name"] == names[r["code"]]
              and close(f(r["gdp_value"]), codes[r["code"]]) for r in out))
    check(9, "Inner join: cada fila del output coincide con el lookup y nº filas = claves comunes", ok,
          f"{len(common)} claves comunes")

    # ---- ID 10: filtrado > mediana ----
    _, rin = read_rows(I("gdp_filter_input.csv"))
    vals = [f(r["gdp_usd"]) for r in rin]
    med = statistics.median(vals)
    expected_rows = {r["country"] for r in rin if f(r["gdp_usd"]) > med}
    out_rows = {r["country"] for r in read_rows(O("gdp_filter_output.csv"))[1]}
    check(10, "Filtrado: output == filas con gdp>mediana (mediana recomputada)", out_rows == expected_rows,
          f"mediana={med:.3g}, {len(out_rows)} filas")

    # ---- ID 11: top-5 desc ----
    _, rin = read_rows(I("gdp_ranking_input.csv"))
    top5 = sorted(rin, key=lambda r: f(r["gdp_usd"]), reverse=True)[:5]
    out = read_rows(O("gdp_top5_output.csv"))[1]
    ok = len(out) == 5 and all(o["country"] == e["country"] and close(f(o["gdp_usd"]), f(e["gdp_usd"]))
                               for o, e in zip(out, top5))
    check(11, "Top-5: orden descendente recomputado coincide exactamente", ok)

    # ---- ID 12: features de fecha ----
    out = read_rows(O("temp_dates_features.csv"))[1]
    ok = all(int(r["year"]) == int(r["date"][:4]) and int(r["month"]) == int(r["date"][5:7])
             and int(r["day"]) == int(r["date"][8:10]) for r in out)
    check(12, "Date features: year/month/day == troceo de la fecha original", ok)

    # ---- ID 13: Celsius -> Kelvin ----
    _, rin = read_rows(I("temp_celsius_k_input.csv"))
    out = {r["date"]: f(r["temperature_k"]) for r in read_rows(O("temp_kelvin_output.csv"))[1]}
    ok = all(close(out[r["date"]], f(r["temperature"]) + 273.15) for r in rin)
    check(13, "C->K: K = C+273.15 verificado fila a fila", ok)

    # ---- ID 14: media movil 7 ----
    _, rin = read_rows(I("temp_rolling_input.csv"))
    temps = [f(r["temperature"]) for r in rin]
    out = [r["rolling_mean_7"] for r in read_rows(O("temp_rolling_output.csv"))[1]]
    ok = True
    for i in range(len(temps)):
        if i < 6:
            ok &= out[i].strip() == "" or out[i].lower() == "nan"
        else:
            ok &= close(f(out[i]), sum(temps[i - 6:i + 1]) / 7)
    check(14, "Rolling-7: media de cada ventana de 7 recomputada; 6 primeras NaN", ok)

    # ---- ID 15: min/max mensual ----
    _, rin = read_rows(I("temp_minmax_input.csv"))
    g = defaultdict(list)
    for r in rin:
        g[r["date"][:7]].append(f(r["temperature"]))
    out = {r["date"]: (f(r["min"]), f(r["max"])) for r in read_rows(O("temp_minmax_output.csv"))[1]}
    ok = set(out) == set(g) and all(close(out[m][0], min(v)) and close(out[m][1], max(v)) for m, v in g.items())
    check(15, "Min/Max mensual: min()/max() puro-Python por mes", ok)

    # ---- ID 16: CSV -> JSON (identidad de registros) ----
    _, rin = read_rows(I("temp_to_json_input.csv"))
    rec = json.load(open(O("temp_records.json"), encoding="utf-8"))
    ok = len(rec) == len(rin) and all(d["date"] == r["date"] and close(d["temperature"], f(r["temperature"]))
                                      for d, r in zip(rec, rin))
    check(16, "CSV->JSON: registros JSON == filas del CSV", ok)

    # ---- ID 17: CSV -> Parquet (identidad) ----
    def t17():
        import pyarrow.parquet as pq  # lectura independiente (no pandas)
        tbl = pq.read_table(O("gdp_output.parquet")).to_pydict()
        _, rin = read_rows(I("gdp_to_parquet_input.csv"))
        n = len(rin)
        cols_ok = set(tbl.keys()) == set(rin[0].keys())
        vals_ok = all(str(tbl["country"][i]) == rin[i]["country"] and
                      str(tbl["code"][i]) == rin[i]["code"] and
                      close(tbl["gdp_usd"][i], f(rin[i]["gdp_usd"])) for i in range(n))
        return cols_ok and vals_ok and len(tbl["country"]) == n
    try: check(17, "CSV->Parquet: contenido identico (leido con pyarrow, no pandas)", t17())
    except Exception as e: check(17, "CSV->Parquet identidad", False, str(e))

    # ---- ID 18: media por especie (Iris) ----
    _, rin = read_rows(I("iris_input.csv"))
    numcols = [c for c in rin[0] if c != "species"]
    g = defaultdict(list)
    for r in rin:
        g[r["species"]].append(r)
    exp_means = {sp: {c: statistics.mean(f(x[c]) for x in rows) for c in numcols} for sp, rows in g.items()}
    out = {r["species"]: r for r in read_rows(O("iris_species_means.csv"))[1]}
    ok = set(out) == set(exp_means) and all(close(f(out[sp][c]), exp_means[sp][c])
                                            for sp in exp_means for c in numcols)
    check(18, "Iris: media por especie de cada columna numerica (statistics.mean)", ok,
          f"{len(exp_means)} especies")

    # ---- ID 19: filtrar setosa ----
    _, rin = read_rows(I("iris_filter_input.csv"))
    exp = [r for r in rin if r["species"] == "setosa"]
    out = read_rows(O("iris_setosa.csv"))[1]
    ok = len(out) == len(exp) and all(r["species"] == "setosa" for r in out)
    check(19, "Iris setosa: output == filas con species==setosa", ok, f"{len(out)} filas")

    # ---- ID 20: dropna ----
    _, rin = read_rows(I("penguins_input.csv"))
    exp = [r for r in rin if all(v.strip() != "" for v in r.values())]
    out = read_rows(O("penguins_clean.csv"))[1]
    out_complete = all(all(v.strip() != "" for v in r.values()) for r in out)
    check(20, "Limpieza: output == filas sin ningun valor vacio (recuento independiente)",
          len(out) == len(exp) and out_complete, f"{len(rin)}->{len(out)} filas")

    # ---- ID 21: masa g->kg ----
    _, rin = read_rows(I("penguins_mass_input.csv"))
    out = read_rows(O("penguins_mass_kg.csv"))[1]
    ok = all(close(f(o["body_mass_kg"]), f(r["body_mass_g"]) / 1000.0) for o, r in zip(out, rin))
    check(21, "Masa: body_mass_kg = body_mass_g/1000 fila a fila", ok)

    # ---- ID 22: pivot largo->ancho ----
    _, rin = read_rows(I("airpassengers_input.csv"))
    longmap = {(r["year"], str(r["month"])): f(r["passengers"]) for r in rin}
    hdr, out = read_rows(O("airpassengers_wide.csv"))
    monthcols = [c for c in hdr if c != "year"]
    ok = True
    for r in out:
        for mc in monthcols:
            key = (r["year"], mc)
            if r[mc].strip() != "" and key in longmap:
                ok &= close(f(r[mc]), longmap[key])
    # y que toda celda del largo aparezca en el ancho
    ncells = sum(1 for r in out for mc in monthcols if r[mc].strip() != "")
    check(22, "Pivot: cada celda (year,month) del ancho == passengers del largo", ok and ncells == len(rin),
          f"{ncells} celdas == {len(rin)} filas long")

    # =================================================================
    # FASE 2 — verificacion independiente de las tareas 23-49
    # =================================================================
    from collections import Counter

    def _pearson(xs, ys):
        n = len(xs); mx = sum(xs) / n; my = sum(ys) / n
        num = sum((a - mx) * (b - my) for a, b in zip(xs, ys))
        den = math.sqrt(sum((a - mx) ** 2 for a in xs) * sum((b - my) ** 2 for b in ys))
        return num / den if den else float("nan")

    # 23 normalizacion min-max
    _, rin = read_rows(I("diabetes_input.csv"))
    tgt = [f(r["target"]) for r in rin]; mn, mx = min(tgt), max(tgt)
    out = read_rows(O("diabetes_norm.csv"))[1]
    check(23, "Normalizacion min-max recomputada fila a fila",
          all(close(f(o["target_minmax"]), (f(o["target"]) - mn) / (mx - mn)) for o in out))

    # 24 estadisticos descriptivos
    cols = ["mean radius", "mean texture", "mean area"]
    _, rin = read_rows(I("bcancer_input.csv"))
    data = {c: [f(r[c]) for r in rin] for c in cols}
    out = {r["column"]: r for r in read_rows(O("bcancer_stats.csv"))[1]}
    check(24, "Estadisticos: mean/std(ddof1)/min/max recomputados",
          all(close(f(out[c]["mean"]), statistics.mean(v)) and close(f(out[c]["std"]), statistics.stdev(v))
              and close(f(out[c]["min"]), min(v)) and close(f(out[c]["max"]), max(v)) for c, v in data.items()),
          f"{len(data)} columnas")

    # 25 matriz de correlacion (Pearson recomputado a mano)
    cols = ["alcohol", "malic_acid", "ash", "magnesium"]
    _, rin = read_rows(I("wine_input.csv"))
    data = {c: [f(r[c]) for r in rin] for c in cols}
    out = {r["feature"]: r for r in read_rows(O("wine_corr.csv"))[1]}
    check(25, "Correlacion: Pearson r recomputado independientemente",
          all(close(f(out[a][b]), _pearson(data[a], data[b]), 1e-4) for a in cols for b in cols))

    # 26 ratio derivado
    out = read_rows(O("linnerud_ratio.csv"))[1]
    check(26, "Ratio situps/pulse fila a fila",
          all(close(f(o["situps_per_pulse"]), f(o["Situps"]) / f(o["Pulse"])) for o in out))

    # 27 dropna(mass)
    _, rin = read_rows(I("planets_clean_input.csv"))
    exp = [r for r in rin if r["mass"].strip() != ""]
    out = read_rows(O("planets_clean.csv"))[1]
    check(27, "dropna(mass): filas con 'mass' no vacio",
          len(out) == len(exp) and all(o["mass"].strip() != "" for o in out), f"{len(rin)}->{len(out)}")

    # 28 filtrado method==Transit
    _, rin = read_rows(I("planets_filter_input.csv"))
    exp = [r for r in rin if r["method"] == "Transit"]
    out = read_rows(O("planets_transit.csv"))[1]
    check(28, "Filtrado method==Transit",
          len(out) == len(exp) and all(o["method"] == "Transit" for o in out), f"{len(out)} filas")

    # 29 top-10 por orbital_period desc
    _, rin = read_rows(I("planets_rank_input.csv"))
    def _op(r):
        v = r["orbital_period"].strip(); return float(v) if v != "" else float("-inf")
    exp_vals = sorted((_op(r) for r in rin), reverse=True)[:10]
    out = read_rows(O("planets_top10.csv"))[1]
    out_vals = sorted((_op(r) for r in out), reverse=True)
    check(29, "Top-10 por orbital_period desc",
          len(out) == 10 and all(close(a, b) for a, b in zip(exp_vals, out_vals)))

    # 30 tip medio por dia
    _, rin = read_rows(I("tips_agg_input.csv"))
    g = defaultdict(list)
    for r in rin: g[r["day"]].append(f(r["tip"]))
    out = {r["day"]: f(r["tip"]) for r in read_rows(O("tips_by_day.csv"))[1]}
    check(30, "tip medio por dia (groupby mean)",
          set(out) == set(g) and all(close(out[k], statistics.mean(v)) for k, v in g.items()))

    # 31 tip_pct
    out = read_rows(O("tips_pct.csv"))[1]
    check(31, "tip_pct = tip/total_bill",
          all(close(f(o["tip_pct"]), f(o["tip"]) / f(o["total_bill"])) for o in out))

    # 32 pivot_table media de tip por day x time
    _, rin = read_rows(I("tips_pivot_input.csv"))
    g = defaultdict(list)
    for r in rin: g[(r["day"], r["time"])].append(f(r["tip"]))
    hdr, out = read_rows(O("tips_pivot.csv"))
    timecols = [c for c in hdr if c != "day"]
    ok = True
    for o in out:
        for tc in timecols:
            key = (o["day"], tc); cell = o[tc].strip()
            ok &= (cell != "" and close(f(cell), statistics.mean(g[key]))) if key in g else (cell == "")
    check(32, "pivot_table media de tip por day x time", ok)

    # 33 mpg medio por origin
    _, rin = read_rows(I("mpg_agg_input.csv"))
    g = defaultdict(list)
    for r in rin: g[r["origin"]].append(f(r["mpg"]))
    out = {r["origin"]: f(r["mpg"]) for r in read_rows(O("mpg_by_origin.csv"))[1]}
    check(33, "mpg medio por origin",
          set(out) == set(g) and all(close(out[k], statistics.mean(v)) for k, v in g.items()))

    # 34 binning horsepower (right-inclusive)
    def _bin(hp):
        if 0 < hp <= 75: return "low"
        if 75 < hp <= 150: return "medium"
        if 150 < hp <= 300: return "high"
        return ""
    out = read_rows(O("mpg_hp_bins.csv"))[1]
    check(34, "binning horsepower [0,75,150,300] right-inclusive",
          all(o["hp_category"] == _bin(f(o["horsepower"])) for o in out))

    # 35 dropna(horsepower)+cast int
    _, rin = read_rows(I("mpg_clean_input.csv"))
    exp = [r for r in rin if r["horsepower"].strip() != ""]
    out = read_rows(O("mpg_clean.csv"))[1]
    check(35, "dropna(horsepower)+cast a int",
          len(out) == len(exp) and all(o["horsepower"].strip() != "" and float(o["horsepower"]) == int(float(o["horsepower"])) for o in out),
          f"{len(rin)}->{len(out)}")

    # 36 crosstab survived x class
    _, rin = read_rows(I("titanic_ct_input.csv"))
    cnt = Counter((r["survived"], r["class"]) for r in rin)
    hdr, out = read_rows(O("titanic_crosstab.csv"))
    classcols = [c for c in hdr if c != "survived"]
    check(36, "crosstab survived x class (conteos)",
          all(int(o[cc]) == cnt.get((o["survived"], cc), 0) for o in out for cc in classcols))

    # 37 tasa de supervivencia por sexo
    _, rin = read_rows(I("titanic_rate_input.csv"))
    g = defaultdict(list)
    for r in rin: g[r["sex"]].append(f(r["survived"]))
    out = {r["sex"]: f(r["survived"]) for r in read_rows(O("titanic_surv_by_sex.csv"))[1]}
    check(37, "tasa de supervivencia por sexo",
          set(out) == set(g) and all(close(out[k], statistics.mean(v)) for k, v in g.items()))

    # 38 melt wide->long
    _, rin = read_rows(I("iris_melt_input.csv"))
    meas = ["sepal_length", "sepal_width", "petal_length", "petal_width"]
    exp = Counter((r["species"], m, round(f(r[m]), 6)) for m in meas for r in rin)
    out = read_rows(O("iris_long.csv"))[1]
    got = Counter((o["species"], o["measurement"], round(f(o["value"]), 6)) for o in out)
    check(38, "melt wide->long (multiset de tripletas)", got == exp, f"{len(out)} filas")

    # 39 resample a media anual
    _, rin = read_rows(I("co2_input.csv"))
    g = defaultdict(list)
    for r in rin: g[r["date"][:4]].append(f(r["co2"]))
    out = {str(int(float(r["year"]))): f(r["co2"]) for r in read_rows(O("co2_annual.csv"))[1]}
    check(39, "resample a media anual (group by year)",
          set(out) == set(g) and all(close(out[y], statistics.mean(v)) for y, v in g.items()), f"{len(g)} anios")

    # 40 diff interanual
    out = read_rows(O("sunspots_diff.csv"))[1]
    vals = [f(o["SUNACTIVITY"]) for o in out]
    ok = out[0]["diff"].strip() == ""
    for i in range(1, len(out)): ok &= close(f(out[i]["diff"]), vals[i] - vals[i - 1])
    check(40, "diff interanual de SUNACTIVITY (1a NaN)", ok)

    # 41 pct_change
    out = read_rows(O("stocks_pct.csv"))[1]
    vals = [f(o["price"]) for o in out]
    ok = out[0]["pct_change"].strip() == ""
    for i in range(1, len(out)): ok &= close(f(out[i]["pct_change"]), vals[i] / vals[i - 1] - 1)
    check(41, "pct_change de price (1a NaN)", ok)

    # 42 forward-fill
    _, rin = read_rows(I("seattle_fill_input.csv"))
    filled = []; last = None
    for r in rin:
        v = r["temp_max"].strip()
        if v != "": last = v
        filled.append(last)
    out = read_rows(O("seattle_filled.csv"))[1]
    check(42, "forward-fill de NaN (temp_max)",
          all(filled[i] is not None and close(f(out[i]["temp_max"]), f(filled[i])) for i in range(len(out))))

    # 43 suma acumulada
    out = read_rows(O("iowa_cumulative.csv"))[1]
    run = 0.0; ok = True
    for o in out:
        run += f(o["net_generation"]); ok &= close(f(o["cumulative"]), run)
    check(43, "suma acumulada de net_generation", ok)

    # 44 value_counts de class
    _, rin = read_rows(I("titanic_vc_input.csv"))
    cnt = Counter(r["class"] for r in rin)
    out = {r["class"]: int(r["count"]) for r in read_rows(O("titanic_class_counts.csv"))[1]}
    check(44, "value_counts de 'class' (dict de conteos)", out == dict(cnt))

    # 45 log10(pop)
    out = read_rows(O("gapminder_logpop.csv"))[1]
    check(45, "log10(pop) fila a fila", all(close(f(o["log_pop"]), math.log10(f(o["pop"]))) for o in out))

    # 46 one-hot origin
    _, rin = read_rows(I("mpg_onehot_input.csv"))
    hdr, out = read_rows(O("mpg_onehot.csv"))
    onecols = [c for c in hdr if c.startswith("origin_")]
    ok = True
    for r, o in zip(rin, out):
        for c in onecols:
            ok &= int(o[c]) == (1 if r["origin"] == c[len("origin_"):] else 0)
    check(46, "one-hot origin (indicadores 0/1)", ok)

    # 47 qcut: cuartiles monotonos y equilibrados
    out = read_rows(O("tips_quartiles.csv"))[1]
    rows = sorted(out, key=lambda o: f(o["total_bill"]))
    order = {"Q1": 1, "Q2": 2, "Q3": 3, "Q4": 4}
    labs = [o["bill_quartile"] for o in rows]
    cnts = Counter(labs); n = len(labs)
    mono = all(order[labs[i]] <= order[labs[i + 1]] for i in range(len(labs) - 1))
    balanced = all(abs(cnts[q] - n / 4) <= 1 for q in order)
    check(47, "qcut: cuartiles ordenados y equilibrados (invariante)",
          mono and balanced and set(cnts) == set(order), f"counts={dict(cnts)}")

    # 48 group-center por mes
    _, rin = read_rows(I("seattle_center_input.csv"))
    g = defaultdict(list)
    for r in rin: g[r["date"][5:7]].append(f(r["temp_max"]))
    means = {m: statistics.mean(v) for m, v in g.items()}
    out = read_rows(O("seattle_centered.csv"))[1]
    check(48, "group-centering por mes (temp_max - media mensual)",
          all(close(f(o["temp_centered"]), f(o["temp_max"]) - means[o["date"][5:7]]) for o in out))

    # 49 CSV -> Excel (identidad, leido con openpyxl)
    import openpyxl
    hdr_in, rin = read_rows(I("gdp_excel_input.csv"))
    wb = openpyxl.load_workbook(O("gdp_output.xlsx")); ws = wb.active
    rowsx = list(ws.iter_rows(values_only=True))
    hx = list(rowsx[0]); body = rowsx[1:]
    ok = hx == hdr_in and len(body) == len(rin)
    for xr_, r in zip(body, rin):
        d = dict(zip(hx, xr_))
        ok &= str(d["country"]) == r["country"] and str(d["code"]) == r["code"] and close(float(d["gdp_usd"]), f(r["gdp_usd"]))
    check(49, "CSV->Excel: contenido identico (openpyxl)", ok)

    # =================================================================
    npass = sum(1 for _, ok, _, _ in results if ok)
    print("\n" + "=" * 64)
    print(f"VERIFICACION INDEPENDIENTE: {npass}/{len(results)} tareas con ground truth correcto")
    print("=" * 64)
    fails = [tid for tid, ok, _, _ in results if not ok]
    if fails:
        print("FALLAN:", fails)
    return not fails


if __name__ == "__main__":
    import sys
    sys.exit(0 if main() else 1)

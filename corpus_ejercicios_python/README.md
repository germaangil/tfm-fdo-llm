# Corpus de tareas — TFM (LLMs + FAIR Digital Objects)

Corpus de **50 tareas** de transformación de datos científicos cotidianos, sobre **datos reales y referenciados** de **20 dominios** y **33 categorías**, generado y reproducible (SEED=42) por `../generar_corpus.ipynb`. El *ground truth* está **verificado de forma independiente** por `../verify_corpus.py` (recálculo con librería estándar de Python o invariantes; sin re-ejecutar el código de la ingesta): **50/50 correctas**.

## Estructura

```
corpus_ejercicios_python/
  corpus_maestro_avanzado.json   # catálogo (1 entrada/tarea)
  inputs/  outputs/              # datos en crudo (DO)
  fdo/task_XX/{input_ro,output_ro}/   # FDO (RO-Crate) de input y output
```

**Dominios (20)**: astronomy, atmospheric, automotive, biology, chemistry, climatology, data_engineering, demographics, ecology, economics, energy, finance, geospatial, geospatial_vector, health, hospitality, macroeconomics, physiology, solar_physics, transportation.

**Categorías (33)**: aggregation, binning, cleaning, correlation, crosstab, cumulative, dataset_union, descriptive_stats, diff, feature_engineering, feature_extraction, fillna, filtering, format_conversion, groupby_rate, groupby_transform, interpolation, log_transform, melt, multi_aggregation, normalization, one_hot, pct_change, pivot_table, quantile_binning, ranking, resample, reshape, rolling_window, spatial_aggregation, temporal_aggregation, unit_conversion, value_counts.

## Tareas
| ID | Dominio | Categoría | Transformación | Dataset |
|---:|---------|-----------|----------------|---------|
| 0 | climatology | format_conversion | NetCDF (.nc) → Zarr (.zarr) | NOAA Reanalysis |
| 1 | geospatial | format_conversion | NetCDF (.nc) → GeoTIFF (.tif) | NOAA Reanalysis |
| 2 | geospatial_vector | format_conversion | Shapefile (.shp) → GeoJSON (.geojson) | world.geo.json |
| 3 | climatology | temporal_aggregation | Daily CSV → Monthly CSV | Daily Min Temps (Melbourne) |
| 4 | climatology | temporal_aggregation | Monthly CSV → Annual CSV | Daily Min Temps (Melbourne) |
| 5 | macroeconomics | spatial_aggregation | Country CSV → Regional (continent) CSV | World Bank GDP |
| 6 | macroeconomics | spatial_aggregation | Country CSV → Total CSV | World Bank GDP |
| 7 | climatology | unit_conversion | Celsius CSV → Fahrenheit CSV | Daily Min Temps (Melbourne) |
| 8 | climatology | interpolation | Missing Values CSV → Clean Continuous CSV | NOAA Reanalysis |
| 9 | macroeconomics | dataset_union | Multiple Input CSVs → Single Merged CSV | World Bank GDP |
| 10 | macroeconomics | filtering | Country CSV → Filtered CSV | World Bank GDP |
| 11 | macroeconomics | ranking | Country CSV → Top-N CSV | World Bank GDP |
| 12 | climatology | feature_extraction | Date CSV → CSV with date parts | Daily Min Temps (Melbourne) |
| 13 | climatology | unit_conversion | Celsius CSV → Kelvin CSV | Daily Min Temps (Melbourne) |
| 14 | climatology | rolling_window | Daily CSV → CSV with rolling mean | Daily Min Temps (Melbourne) |
| 15 | climatology | multi_aggregation | Daily CSV → Monthly min/max CSV | Daily Min Temps (Melbourne) |
| 16 | data_engineering | format_conversion | CSV → JSON (records) | Daily Min Temps (Melbourne) |
| 17 | data_engineering | format_conversion | CSV → Parquet (.parquet) | World Bank GDP |
| 18 | biology | aggregation | Iris CSV → Per-species means CSV | Fisher Iris |
| 19 | biology | filtering | Iris CSV → Filtered CSV | Fisher Iris |
| 20 | ecology | cleaning | Penguins CSV → Clean CSV | Palmer Penguins |
| 21 | ecology | unit_conversion | Penguins CSV → CSV with kg column | Palmer Penguins |
| 22 | transportation | reshape | Long CSV → Wide CSV (pivot) | Air Passengers |
| 23 | health | normalization | CSV → CSV with normalized column | Diabetes (sklearn) |
| 24 | health | descriptive_stats | CSV → Summary stats CSV | Breast Cancer (UCI) |
| 25 | chemistry | correlation | CSV → Correlation matrix CSV | Wine (UCI) |
| 26 | physiology | feature_engineering | CSV → CSV with ratio column | Linnerud (sklearn) |
| 27 | astronomy | cleaning | CSV → Clean CSV | Exoplanets |
| 28 | astronomy | filtering | CSV → Filtered CSV | Exoplanets |
| 29 | astronomy | ranking | CSV → Top-N CSV | Exoplanets |
| 30 | hospitality | aggregation | CSV → Grouped means CSV | Tips |
| 31 | hospitality | feature_engineering | CSV → CSV with ratio column | Tips |
| 32 | hospitality | pivot_table | CSV → Pivot table CSV | Tips |
| 33 | automotive | aggregation | CSV → Grouped means CSV | Auto MPG (UCI) |
| 34 | automotive | binning | CSV → CSV with category column | Auto MPG (UCI) |
| 35 | automotive | cleaning | CSV → Clean CSV | Auto MPG (UCI) |
| 36 | demographics | crosstab | CSV → Crosstab CSV | Titanic |
| 37 | demographics | groupby_rate | CSV → Group rate CSV | Titanic |
| 38 | biology | melt | Wide CSV → Long CSV (melt) | Fisher Iris |
| 39 | atmospheric | resample | CSV time series → Annual mean CSV | Mauna Loa CO2 |
| 40 | solar_physics | diff | CSV time series → CSV with diff column | Sunspots (SIDC) |
| 41 | finance | pct_change | CSV time series → CSV with pct_change column | Stocks (vega) |
| 42 | climatology | fillna | CSV with NaN → Forward-filled CSV | Seattle Weather |
| 43 | energy | cumulative | CSV time series → CSV with cumulative column | Iowa Electricity |
| 44 | demographics | value_counts | CSV → Counts CSV | Titanic |
| 45 | economics | log_transform | CSV → CSV with log column | Gapminder |
| 46 | automotive | one_hot | CSV → One-hot CSV | Auto MPG (UCI) |
| 47 | hospitality | quantile_binning | CSV → CSV with quartile column | Tips |
| 48 | climatology | groupby_transform | CSV → CSV with centered column | Seattle Weather |
| 49 | data_engineering | format_conversion | CSV → Excel (.xlsx) | World Bank GDP |

## Referencias de datasets

- **NOAA NCEP/NCAR Reanalysis** — Kalnay et al. (1996), *Bull. Amer. Meteor. Soc.* DOI:10.1175/1520-0477(1996)077<0437:TNYRP>2.0.CO;2 (vía `xarray.tutorial`).
- **World Bank GDP** — indicador NY.GDP.MKTP.CD, https://data.worldbank.org · https://github.com/datasets/gdp
- **world.geo.json** — Natural Earth (dominio público), https://github.com/johan/world.geo.json
- **Daily Minimum Temperatures (Melbourne)** — Australian Bureau of Meteorology / Time Series Data Library. https://github.com/jbrownlee/Datasets
- **Fisher Iris** — Fisher (1936), UCI ML Repository. DOI:10.24432/C56C76
- **Palmer Penguins** — Horst, Hill & Gorman (2020). DOI:10.5281/zenodo.3960218
- **Air Passengers** — Box & Jenkins (1976); mirror seaborn-data.
- **Diabetes** — Efron, Hastie, Johnstone & Tibshirani (2004), *Annals of Statistics*. DOI:10.1214/009053604000000067 (scikit-learn).
- **Breast Cancer Wisconsin (Diagnostic)** — Wolberg et al., UCI ML Repository. DOI:10.24432/C5DW2B (scikit-learn).
- **Wine** — UCI ML Repository. DOI:10.24432/C5PC7J (scikit-learn).
- **Linnerud** — Tenenhaus (1998); scikit-learn `load_linnerud`.
- **Exoplanets (planets)** — NASA Exoplanet Archive / Open Exoplanet Catalogue; mirror seaborn-data. https://exoplanetarchive.ipac.caltech.edu/
- **Tips** — Bryant & Smith (1995), *Practical Data Analysis*; mirror seaborn-data.
- **Auto MPG** — UCI ML Repository. DOI:10.24432/C5859H; mirror seaborn-data.
- **Titanic** — Encyclopedia Titanica; mirror seaborn-data. https://www.encyclopedia-titanica.org/
- **Mauna Loa CO2** — Keeling & Whorf, Scripps/NOAA; statsmodels. DOI:10.3334/CDIAC/atg.035
- **Sunspots** — SIDC/SILSO, Royal Observatory of Belgium; statsmodels. https://www.sidc.be/SILSO/
- **Stocks / Seattle Weather / Iowa Electricity / Gapminder** — vega-datasets. https://github.com/vega/vega-datasets (Gapminder: https://www.gapminder.org/data/).

## Notas de método

- **Muestreo aleatorio reproducible** (`sample(random_state=42)`; ventana aleatoria contigua para datos gridded/series donde el orden importa). Sustituye al `.head()` previo, que sesgaba a las primeras filas.
- **Consistencia input/output**: cada output se calcula del mismo subconjunto muestreado en la misma ejecución.
- **Verificación independiente del ground truth** (`verify_corpus.py`): cada output se comprueba por un camino de cálculo distinto al de la ingesta.
- **DO vs FDO** (variable del experimento): ambas condiciones muestran el mismo *preview* de datos en crudo; la condición **FDO añade** la metadata FAIR del Digital Object. El RO-Crate en disco se conserva íntegro (RO-Crate 1.1).
- **Prompts sin información de la tarea** (de-confusión): las dos plantillas (`base` = instrucción mínima; `detailed` = instrucción genérica con reglas de calidad de código) **no contienen** descripción de la tarea, dominio ni categoría. Esa semántica vive **únicamente en el FDO** (campo `description`, contexto científico, unidades, procedencia). Así el eje del prompt mide solo el *estilo/explicitud* de la instrucción y el eje **DO/FDO aísla el efecto de la metadata FAIR** (antes el `detailed` filtraba la descripción de la tarea también a la rama DO, enmascarando la aportación del FDO). En la rama DO el modelo infiere la transformación observando input→output.
- **Representación 'FDO limpio'** (`prompts.py:build_fdo_context`): se extraen del RO-Crate los campos FAIR esenciales (PID, `conformsTo`, licencia, descripción, `creator`, keywords, contexto científico, formato/variables/esquema por fichero y procedencia `CreateAction`), descartando el *plumbing* JSON-LD (`@context`, entidad auto-descriptora, anclas `@id`, rutas). Decisión *a priori* aplicada por igual a los 3 modelos.
- **Tamaño reducido** a propósito, para caber en la ventana de contexto de LLMs open-source pequeños.
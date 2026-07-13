# TFM — LLMs + FAIR Digital Objects para generación de código

Código y datos del Trabajo Fin de Máster que evalúa si los **modelos de lenguaje (LLMs)**
generan mejor código en tareas científicas cotidianas cuando los datos de contexto se les
entregan encapsulados como **FAIR Digital Objects (FDO)** —con **RO-Crate 1.1**— en lugar de
como datos en crudo (**Digital Objects, DO**).

**Corpus archivado (DOI):** https://doi.org/10.5281/zenodo.21229763

## Diseño del experimento

Para cada tarea se evalúa una rejilla **2×2**: `{prompt base, prompt detallado} × {DO, FDO}`.
La descripción de la tarea, el dominio y las unidades viven **solo en el FDO** (no en el prompt),
de modo que el eje del prompt mide el estilo de la instrucción y el eje **DO/FDO aísla el efecto
de la metadata FAIR**. Se prueban 3 modelos abiertos de distinto tamaño/arquitectura
(Qwen2.5-0.5B, Gemma-2-2B, Mistral-7B en 4-bit).

Cada código generado se ejecuta de forma aislada y su salida se compara **fichero a fichero**
(con tolerancia numérica y por formato) contra la salida esperada; veredicto `success` /
`wrong_output` / `exec_error`.

## Estructura del repositorio

```
generar_corpus.ipynb          # genera/regenera el corpus (local, CPU; reproducible, semilla fija)
verify_corpus.py              # verifica el ground truth de forma INDEPENDIENTE (50/50)
prompts.py                    # plantillas de prompt y construcción del contexto DO/FDO
evallib.py                    # ejecución aislada del código + comparación multiformato
Benchmark_3_modelos.ipynb     # evaluación de los 3 modelos en la rejilla 2×2 (Google Colab, GPU)
corpus_ejercicios_python/
  corpus_maestro_avanzado.json  # catálogo maestro (1 entrada por tarea)
  inputs/  outputs/             # datos de entrada / salida esperada en crudo (DO)
  fdo/task_XX/{input_ro,output_ro}/   # FDO (RO-Crate) de input y de output
  respuestas/<modelo>/          # código .py generado por cada LLM (evidencia cruda)
  README.md                     # tabla de las 50 tareas + referencias de todos los datasets
resultados/                   # resultados_<modelo>.csv y resultados_TODOS.csv
tablas/                       # tablas LaTeX (resultados 2×2 + McNemar; veredictos)
figuras/                      # figuras de resultados (PNG)
```

## El corpus

**50 tareas** de transformación de datos habituales en ciencia (agregaciones, joins, filtrado,
ranking, remodelado *pivot/melt/crosstab*, estadística y correlaciones, series temporales
*resample/diff/pct_change/rolling/interpolación/fillna*, ingeniería de variables, normalización,
discretización, *one-hot*, conversiones de formato…), en **~20 dominios** y **~33 categorías**,
para evitar sesgos hacia un único tipo de tarea.

Todos los datos son **reales y referenciados** (no sintéticos): NOAA NCEP/NCAR Reanalysis,
World Bank, scikit-learn/UCI, statsmodels, seaborn-data, vega-datasets, entre otras. Cada fuente
está citada en `corpus_ejercicios_python/README.md`. El corpus guarda subconjuntos pequeños de
los datasets originales, muestreados de forma aleatoria y reproducible (`SEED=42`).

**Rigor del ground truth:** cada salida esperada se verifica con `verify_corpus.py` por un
**camino de cálculo independiente** (recálculo con la librería estándar de Python o comprobación
de invariantes; nunca reejecutando el código de la ingesta) → **50/50 correctas**.

## Resultados (resumen)

**Accuracy media** (fracción de tareas resueltas), DO → FDO: **global 23.0% → 36.3%**; por
modelo, Qwen2.5-0.5B 7% → 35%, Gemma-2-2B 40% → 57%, Mistral-7B 22% → 17%.

Efecto del encapsulado FAIR (test de McNemar pareado **unilateral**, DO vs FDO dentro de cada
tarea y prompt; hipótesis H1: FDO ≥ DO):

| Modelo | FDO&gt;DO | DO&gt;FDO | p (unilateral) |
|---|---:|---:|---|
| Qwen2.5-0.5B | 31 | 3 | 3.8e-7 |
| Gemma-2-2B | 27 | 10 | 0.004 |
| Mistral-7B (4-bit) | 11 | 16 | 0.876 |
| **Global** | **69** | **29** | **3.3e-5** |

El FDO mejora de forma estadísticamente significativa la generación de código (p &lt; 0.05),
sobre todo en los modelos más pequeños; Mistral-7B es la excepción (no mejora con FDO: con el
prompt mínimo tiende a reproducir la metadata como código y trunca). Detalle en `tablas/` y
`figuras/`.

## Reproducir

Local (CPU) — generar y verificar el corpus:
```bash
pip install -r requirements.txt
jupyter notebook generar_corpus.ipynb      # regenera corpus_ejercicios_python/
python verify_corpus.py                    # -> 50/50 ground truth correctos
```
Evaluación de los LLMs (Google Colab con **GPU**): abrir `Benchmark_3_modelos.ipynb`, montar la
carpeta en Drive, definir el secreto `HF_TOKEN` (necesario para Gemma, que es *gated*) y ejecutar.
Las dependencias del modelo (`transformers`, `accelerate`, `bitsandbytes`, `torch`) se instalan
en el propio notebook.

## Licencia

- **Datos** (corpus): Creative Commons Attribution 4.0 (**CC-BY-4.0**), como declaran los RO-Crate.
  Los subconjuntos proceden de fuentes públicas y se redistribuyen con atribución bajo sus
  licencias originales; ver las referencias en `corpus_ejercicios_python/README.md`.
- **Código**: MIT (ver `LICENSE` si se incluye).

## Cita

Si usas este trabajo, cita el corpus mediante su DOI de Zenodo:
https://doi.org/10.5281/zenodo.21229763

import csv
import os
from datetime import datetime
from urllib.parse import urljoin

# Input file metadata
input_metadata = {
    "conformsTo": "RO-Crate 1.1 (FAIR Digital Object / Research Object)",
    "identifier": "https://doi.org/10.3334/CDIAC/atg.035",
    "license": "https://creativecommons.org/licenses/by/4.0/",
    "name": "Task 39 (INPUT) - resample",
    "description": "Aggregate the CO2 time series to annual (calendar-year) means. Output columns: year, co2.",
    "creator": "German (UPM)",
    "keywords": [
        "FAIR Digital Objects",
        "Research Object",
        "LLM Benchmark",
        "Code Generation",
        "atmospheric",
        "resample"
    ],
    "scientific context": "atmospheric / resample",
    "domain metadata": {
        "dataset": "Mauna Loa CO2 (Scripps/NOAA)"
    },
    "file": {
        "encodingFormat": "text/csv",
        "contentSize": "2170 bytes",
        "variables": ["date", "co2"],
        "shape": "120 rows x 2 cols",
        "numericColumns": ["co2"],
        "categoricalColumns": ["date"],
        "hasMissingValues": "False"
    }
}

# Output file metadata
output_metadata = {
    "conformsTo": "RO-Crate 1.1 (FAIR Digital Object / Research Object)",
    "identifier": "https://doi.org/10.3334/CDIAC/atg.035",
    "license": "https://creativecommons.org/licenses/by/4.0/",
    "name": "Task 39 (OUTPUT) - resample",
    "description": "Aggregate the CO2 time series to annual (calendar-year) means. Output columns: year, co2.",
    "creator": "German (UPM)",
    "keywords": [
        "FAIR Digital Objects",
        "Research Object",
        "LLM Benchmark",
        "Code Generation",
        "atmospheric",
        "resample"
    ],
    "scientific context": "atmospheric / resample",
    "domain metadata": {
        "dataset": "Mauna Loa CO2 (Scripps/NOAA)"
    },
    "file": {
        "encodingFormat": "text/csv",
        "contentSize": "686 bytes",
        "variables": ["year", "co2"],
        "shape": "40 rows x 2 cols",
        "numericColumns": ["year", "co2"],
        "hasMissingValues": "False"
    },
    "provenance": {
import pandas as pd

# Read input data
data = pd.read_csv('co2_input.csv', parse_dates=['date'], index_col='date')

# Calculate annual means
data_annual = data.resample('A').mean()

# Rename columns
data_annual.columns = ['year', 'co2']

# Write output data
data_annual.to_csv('co2_annual.csv', index=False)

# Define input and output FDO metadata
input_fdo = {
    "conformsTo": "RO-Crate 1.1 (FAIR Digital Object / Research Object)",
    "identifier": "https://doi.org/10.3334/CDIAC/atg.035",
    "license": "https://creativecommons.org/licenses/by/4.0/",
    "name": "Task 39 (INPUT) - resample",
    "description": "Aggregate the CO2 time series to annual (calendar-year) means. Output columns: year, co2.",
    "creator": "German (UPM)",
    "keywords": ["FAIR Digital Objects", "Research Object", "LLM Benchmark", "Code Generation", "atmospheric", "resample"],
    "scientific context": "atmospheric / resample",
    "domain metadata": {"dataset": "Mauna Loa CO2 (Scripps/NOAA)"},
    "file": {
        "encodingFormat": "text/csv",
        "contentSize": 2170,
        "variables": ["date", "co2"],
        "shape": (120, 2),
        "numericColumns": ["co2"],
        "categoricalColumns": ["date"],
        "hasMissingValues": False
    }
}

output_fdo = {
    "conformsTo": "RO-Crate 1.1 (FAIR Digital Object / Research Object)",
    "identifier": "https://doi.org/10.3334/CDIAC/atg.035",
    "license": "https://creativecommons.org/licenses/by/4.0/",
    "name": "Task 39 (OUTPUT) - resample",
    "description": "Aggregate the CO2 time series to annual (calendar-year) means. Output columns: year, co2.",
    "creator": "German (UPM)",
    "keywords": ["FAIR Digital Objects", "Research Object", "LLM Benchmark", "Code Generation", "atmospheric", "resample"],
    "scientific context": "atmospheric / resample",
    "domain metadata": {"dataset": "Mauna Loa CO2 (Scripps/NOAA)"},
    "file": {
        "encodingFormat": "text/csv",
        "contentSize": 686,
        "variables": ["year", "co2"],
        "shape": (40, 2),
        "numericColumns": ["year", "co2"],
        "hasMissingValues": False
    },
    "provenance": {
        "CreateAction": {
            "input": "
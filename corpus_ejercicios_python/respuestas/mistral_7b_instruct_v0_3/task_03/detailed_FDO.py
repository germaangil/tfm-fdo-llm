import pandas as pd

# Read input data
input_data = pd.read_csv('temp_diaria_real.csv', parse_dates=['date'], index_col='date')

# Calculate monthly averages
monthly_averages = input_data.resample('M').mean()

# Write output data
monthly_averages.to_csv('temp_mensual_real.csv', index_label='date')

# Define input and output FDO metadata
input_fdo = {
    "conformsTo": "RO-Crate 1.1 (FAIR Digital Object / Research Object)",
    "identifier": {"PID": "https://github.com/jbrownlee/Datasets"},
    "license": "https://creativecommons.org/licenses/by/4.0/",
    "name": "Task 3 (INPUT) - temporal_aggregation",
    "description": "Aggregate the daily real temperature records into monthly averages.",
    "creator": "German (UPM)",
    "keywords": [
        "FAIR Digital Objects",
        "Research Object",
        "LLM Benchmark",
        "Code Generation",
        "climatology",
        "temporal_aggregation"
    ],
    "scientific context": "climatology / temporal_aggregation",
    "domain metadata": {"variable": "daily_min_temperature"},
    "file": {
        "encodingFormat": "text/csv",
        "contentSize": 1519,
        "variables": ["date", "temperature"],
        "shape": str(input_data.shape),
        "numericColumns": ["temperature"],
        "categoricalColumns": ["date"],
        "hasMissingValues": "False"
    }
}

output_fdo = {
    **input_fdo,
    "file": {
        **input_fdo["file"],
        "contentSize": 300,
        "variables": ["date", "temperature"],
        "shape": str(monthly_averages.shape),
        "provenance": {"CreateAction": f"input={'temp_diaria_real.csv'}; output={'temp_mensual_real.csv'}; instrument=Python Scientific Data Stack"}
    }
}
import pandas as pd

# Read input data
input_data = pd.read_csv('gdp_regiones_raw.csv')

# Group by region and sum gdp_value
output_data = input_data.groupby('region')['gdp_value'].sum().reset_index()

# Write output data
output_data.to_csv('gdp_continentes_real.csv', index=False)

# Output FDO metadata
output_fdo = {
    "conformsTo": "RO-Crate 1.1 (FAIR Digital Object / Research Object)",
    "identifier": "https://data.worldbank.org/",
    "license": "https://creativecommons.org/licenses/by/4.0/",
    "name": "Task 5 (OUTPUT) - spatial_aggregation",
    "description": "Aggregate country-level GDP statistics up to their continent (the 'region' column), summing 'gdp_value' for each region.",
    "creator": "German (UPM)",
    "keywords": [
        "FAIR Digital Objects",
        "Research Object",
        "LLM Benchmark",
        "Code Generation",
        "macroeconomics",
        "spatial_aggregation"
    ],
    "scientific context": "macroeconomics / spatial_aggregation",
    "domain metadata": {
        "metric": "GDP_by_continent",
        "region_source": "country_converter ISO3->continent (Stadler 2017, JOSS)"
    },
    "file": {
        "encodingFormat": "text/csv",
        "contentSize": len(str(output_data)),
        "variables": output_data.columns.tolist(),
        "shape": output_data.shape,
        "numericColumns": ['gdp_value'],
        "categoricalColumns": ['region'],
        "hasMissingValues": False
    },
    "provenance": {
        "CreateAction": {
            "input": "gdp_regiones_raw.csv",
            "output": "gdp_continentes_real.csv",
            "instrument": "Python Scientific Data Stack"
        }
    }
}
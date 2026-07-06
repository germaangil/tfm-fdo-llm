import pandas as pd

# Read input file
input_df = pd.read_csv('planets_filter_input.csv')

# Filter dataframe based on condition
output_df = input_df[input_df['method'] == 'Transit']

# Write output file
output_df.to_csv('planets_transit.csv', index=False)

# Define input and output FDO metadata
input_fdo = {
    "conformsTo": "RO-Crate 1.1 (FAIR Digital Object / Research Object)",
    "identifier": "https://exoplanetarchive.ipac.caltech.edu/",
    "license": "https://creativecommons.org/licenses/by/4.0/",
    "name": "Task 28 (INPUT) - filtering",
    "description": "Keep only the rows whose 'method' column equals 'Transit'.",
    "creator": "German (UPM)",
    "keywords": [
        "FAIR Digital Objects",
        "Research Object",
        "LLM Benchmark",
        "Code Generation",
        "astronomy",
        "filtering"
    ],
    "scientific context": "astronomy / filtering",
    "domain metadata": {
        "filter_value": "Transit"
    },
    "file": {
        "encodingFormat": "text/csv",
        "contentSize": 1525,
        "variables": ["method", "number", "orbital_period", "mass", "distance", "year"],
        "shape": "40 rows x 6 cols",
        "numericColumns": ["number", "orbital_period", "mass", "distance", "year"],
        "categoricalColumns": ["method"],
        "hasMissingValues": True
    }
}

output_fdo = {
    "conformsTo": "RO-Crate 1.1 (FAIR Digital Object / Research Object)",
    "identifier": "https://exoplanetarchive.ipac.caltech.edu/",
    "license": "https://creativecommons.org/licenses/by/4.0/",
    "name": "Task 28 (OUTPUT) - filtering",
    "description": "Keep only the rows whose 'method' column equals 'Transit'.",
    "creator": "German (UPM)",
    "keywords": [
        "FAIR Digital Objects",
        "Research Object",
        "LLM Benchmark",
        "Code Generation",
        "astronomy",
        "filtering"
    ],
    "scientific context": "astronomy / filtering",
    "domain metadata": {
        "filter_value": "Transit"
    },
    "file": {
        "encodingFormat": "text/csv",
        "contentSize": 389,
        "variables": ["method", "number", "orbital_period", "mass", "distance", "year"],
        "shape": "12 rows x 6 cols",
        "numericColumns": ["number", "orbital_period", "mass", "distance", "year"],
        "categoricalColumns": ["method"],
        "hasMissingValues": True
import pandas as pd
import faiss
import json

# Read the input CSV file
input_df = pd.read_csv('gdp_to_parquet_input.csv', header=None)

# Generate FAIR metadata for the input file
input_fdo = {
    "conformsTo": "RO-Crate 1.1 (FAIR Digital Object / Research Object)",
    "identifier": {"PID": "https://data.worldbank.org/"},
    "license": "https://creativecommons.org/licenses/by/4.0/",
    "name": "Task 17 (INPUT) - format_conversion",
    "description": "Read the CSV and write it out as an Apache Parquet file, preserving columns and dtypes, without the index.",
    "creator": "German (UPM)",
    "keywords": [
        "FAIR Digital Objects",
        "Research Object",
        "LLM Benchmark",
        "Code Generation",
        "data_engineering",
        "format_conversion"
    ],
    "scientific context": "data_engineering / format_conversion",
    "domain metadata": {"target": "csv"},
    "file": "gdp_to_parquet_input.csv",
    "encodingFormat": "text/csv",
    "contentSize": len(input_df),
    "variables": input_df.columns.tolist(),
    "shape": str(input_df.shape),
    "numericColumns": ["gdp_usd"],
    "categoricalColumns": input_df.select_dtypes(include=['object', 'category']).columns.tolist(),
    "hasMissingValues": False
}

# Write the input DataFrame as a Parquet file
input_df.to_parquet('gdp_output.parquet', engine='pyarrow')

# Generate FAIR metadata for the output file
output_fdo = {
    "conformsTo": "RO-Crate 1.1 (FAIR Digital Object / Research Object)",
    "identifier": {"PID": "https://data.worldbank.org/"},
    "license": "https://creativecommons.org/licenses/by/4.0/",
    "name": "Task 17 (OUTPUT) - format_conversion",
    "description": "Read the CSV and write it out as an Apache Parquet file, preserving columns and dtypes, without the index.",
    "creator": "German (UPM)",
    "keywords": [
        "FAIR Digital Objects",
        "Research Object",
        "LLM Benchmark",
        "Code Generation",
        "data_engineering",
        "format_conversion"
    ],
    "scientific context": "data_engineering / format_conversion",
    "domain metadata": {"target": "parquet"},
    "file": "gdp_output.parquet",
    "encodingFormat": "application/vnd.apache.par
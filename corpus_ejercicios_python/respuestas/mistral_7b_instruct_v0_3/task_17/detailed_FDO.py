import pandas as pd

# Read the input CSV file
df = pd.read_csv('gdp_to_parquet_input.csv', index_col=False)

# Write the output Parquet file
df.to_parquet('gdp_output.parquet', engine='pyarrow')

# Define the FAIR metadata for the output file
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
    "file": {
        "encodingFormat": "application/vnd.apache.parquet",
        "contentSize": str(round(os.path.getsize('gdp_output.parquet') / 1024, 2)) + " bytes",
        "variables": list(df.columns),
        "shape": str(df.shape),
        "numericColumns": ["gdp_usd"],
        "categoricalColumns": list(df.dtypes[df.dtypes != "float64"].index),
        "hasMissingValues": "False"
    },
    "provenance": {
        "CreateAction": {
            "input": "gdp_to_parquet_input.csv",
            "output": "gdp_output.parquet",
            "instrument": "Python Scientific Data Stack"
        }
    }
}

# Save the FAIR metadata for the output file
with open('gdp_output.parquet.json', 'w') as f:
    json.dump(output_fdo, f, indent=4)
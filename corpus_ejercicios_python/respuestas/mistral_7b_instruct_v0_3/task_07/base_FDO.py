import csv
import pandas as pd

# Read the input CSV file
input_df = pd.read_csv('temp_celsius_raw.csv')

# Perform the unit conversion
input_df['temperature_f'] = (input_df['temperature'] * 9 / 5) + 32

# Write the output CSV file
output_df = input_df[['date', 'temperature_f']]
output_df.to_csv('temp_fahrenheit_real.csv', index=False)

# Generate the FAIR metadata for the input file
input_fdo = {
    "conformsTo": "RO-Crate 1.1 (FAIR Digital Object / Research Object)",
    "identifier": {"PID": "https://github.com/jbrownlee/Datasets"},
    "license": "https://creativecommons.org/licenses/by/4.0/",
    "name": "Task 7 (INPUT) - unit_conversion",
    "description": "Convert the 'temperature' column from Celsius to Fahrenheit using the formula (C * 9/5) + 32. Save only the date and the new 'temperature_f' column.",
    "creator": "German (UPM)",
    "keywords": ["FAIR Digital Objects", "Research Object", "LLM Benchmark", "Code Generation", "climatology", "unit_conversion"],
    "scientific context": "climatology / unit_conversion",
    "domain metadata": {"source_unit": "Celsius", "target_unit": "Fahrenheit"},
    "file": {
        "encodingFormat": "text/csv",
        "contentSize": len(input_df.to_csv()),
        "variables": list(input_df.columns),
        "shape": str(input_df.shape),
        "numericColumns": list(input_df.select_dtypes(include=['float64', 'int64']).columns),
        "categoricalColumns": list(input_df.select_dtypes(include=['object', 'category']).columns),
        "hasMissingValues": str(input_df.isnull().sum().sum() == 0)
    }
}

# Generate the FAIR metadata for the output file
output_fdo = {
    "conformsTo": "RO-Crate 1.1 (FAIR Digital Object / Research Object)",
    "identifier": {"PID": "https://github.com/jbrownlee/Datasets"},
    "license": "https://creativecommons.org/licenses/by/4.0/",
    "name": "Task 7 (OUTPUT) - unit_conversion",
    "description": "Convert the 'temperature' column from Celsius to Fahrenheit using the formula (C * 9/5) + 32. Save only the date and the new 'temperature_f' column.",
    "creator": "German (UPM)",
    "keywords": ["FAIR
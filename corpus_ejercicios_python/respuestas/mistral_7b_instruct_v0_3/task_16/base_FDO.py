import csv
import json
import os

# Read the input CSV file
input_file = 'temp_to_json_input.csv'
data = []
with open(input_file, 'r') as csvfile:
    reader = csv.DictReader(csvfile)
    for row in reader:
        data.append(row)

# Write the output JSON file
output_file = 'temp_records.json'
with open(output_file, 'w') as jsonfile:
    json.dump(data, jsonfile, indent=4)

# FAIR metadata for the input file
input_fdo = {
    "conformsTo": "RO-Crate 1.1 (FAIR Digital Object / Research Object)",
    "identifier": {"PID": "https://github.com/jbrownlee/Datasets"},
    "license": "https://creativecommons.org/licenses/by/4.0/",
    "name": "Task 16 (INPUT) - format_conversion",
    "description": "Read the CSV and export it as a JSON array of row objects (orient='records').",
    "creator": "German (UPM)",
    "keywords": ["FAIR Digital Objects", "Research Object", "LLM Benchmark", "Code Generation", "data_engineering", "format_conversion"],
    "scientific context": "data_engineering / format_conversion",
    "domain metadata": {"json_orient": "records"},
    "file": {
        "encodingFormat": "text/csv",
        "contentSize": os.path.getsize(input_file),
        "variables": ["date", "temperature"],
        "shape": f"{reader.shape[0]} rows x {reader.fieldnames.__len__()} cols",
        "numericColumns": ["temperature"],
        "categoricalColumns": ["date"],
        "hasMissingValues": "False"
    }
}

# FAIR metadata for the output file
output_fdo = {
    "conformsTo": "RO-Crate 1.1 (FAIR Digital Object / Research Object)",
    "identifier": {"PID": "https://github.com/jbrownlee/Datasets"},
    "license": "https://creativecommons.org/licenses/by/4.0/",
    "name": "Task 16 (OUTPUT) - format_conversion",
    "description": "Read the CSV and export it as a JSON array of row objects (orient='records').",
    "creator": "German (UPM)",
    "keywords": ["FAIR Digital Objects", "Research Object", "LLM Benchmark", "Code Generation", "data_engineering", "format_conversion"],
    "scientific context": "data_engineering / format_conversion",
    "domain metadata": {"json_orient": "records"},
    "file": {
        "encodingFormat": "application/json",
        "contentSize": os.path.getsize(output_file),
import csv
import sys
from typing import Dict

def generate_fdo(file_name: str, content_size: int, variables: list, shape: tuple, numeric_columns: list, categorical_columns: list, has_missing_values: bool) -> Dict:
    return {
        "conformsTo": "RO-Crate 1.1 (FAIR Digital Object / Research Object)",
        "identifier (PID)": f"https://exoplanetarchive.ipac.caltech.edu/{file_name}",
        "license": "https://creativecommons.org/licenses/by/4.0/",
        "name": f"Task 28 ({file_name.split('_')[1]} - filtering)",
        "description": f"Keep only the rows whose {'', ''.join(categorical_columns)} column equals 'Transit'.",
        "creator": "German (UPM)",
        "keywords": "FAIR Digital Objects, Research Object, LLM Benchmark, Code Generation, astronomy, filtering",
        "scientific context": "astronomy / filtering",
        "domain metadata": {"filter_value": "Transit"},
        "file": file_name,
        "encodingFormat": "text/csv",
        "contentSize": content_size,
        "variables": ", ".join(variables),
        "shape": f"{shape[0]} rows x {shape[1]} cols",
        "numericColumns": ", ".join(numeric_columns),
        "categoricalColumns": ", ".join(categorical_columns),
        "hasMissingValues": str(has_missing_values).lower()
    }

def main():
    input_file = "planets_filter_input.csv"
    output_file = "planets_transit.csv"

    with open(input_file, "r") as input_csv, open(output_file, "w", newline="") as output_csv:
        reader = csv.DictReader(input_csv)
        writer = csv.DictWriter(output_csv, fieldnames=reader.fieldnames)
        writer.writeheader()

        for row in reader:
            if row["method"] == "Transit":
                writer.writerow(row)

    input_fdo = generate_fdo(input_file, sum(1 for row in open(input_file, "rb")), reader.fieldnames, reader.shape, reader.numeric, reader.categorical, reader.has_missing_values)
    output_fdo = generate_fdo(output_file, sum(1 for row in open(output_file, "rb")), reader.fieldnames, (len(list(filter(lambda row: row["method"] == "Transit", reader))), reader.shape[1]), reader.numeric, reader.categorical, reader.has_missing_values)

    print(f"=== INPUT
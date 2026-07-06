import csv
import sys
from typing import List

def read_csv(file_name: str) -> List[List[str]]:
    with open(file_name, 'r') as csvfile:
        reader = csv.reader(csvfile)
        data = list(reader)
        # Remove the header row
        data = data[1:]
    return data

def write_csv(data: List[List[str]], file_name: str):
    with open(file_name, 'w', newline='') as csvfile:
        writer = csv.writer(csvfile)
        writer.writerows(data)

def convert_to_kelvin(data: List[List[str]]):
    for row in data:
        row[1] = str(float(row[1]) + 273.15)

def generate_fdo_metadata(file_name: str, source_unit: str, target_unit: str) -> str:
    return f"""conformsTo: RO-Crate 1.1 (FAIR Digital Object / Research Object)
identifier (PID): https://github.com/jbrownlee/Datasets
license: https://creativecommons.org/licenses/by/4.0/
name: Task 13 - unit_conversion
description: Convert the '{source_unit}' column to '{target_unit}'.
creator: German (UPM)
keywords: FAIR Digital Objects, Research Object, LLM Benchmark, Code Generation, climatology, unit_conversion
scientific context: climatology / unit_conversion
domain metadata: {"source_unit": "{source_unit}", "target_unit": "{target_unit}"}
file: {file_name}
  encodingFormat: text/csv
  contentSize: {len(data) * len(data[0])} bytes
  variables: {', '.join(data[0])}
  shape: {len(data)} rows x {len(data[0])} cols
  numericColumns: {', '.join([col for col in data[0] if col != 'date'])}
  categoricalColumns: date
  hasMissingValues: False
provenance (CreateAction): input=temp_celsius_k_input.csv; output=temp_kelvin_output.csv; instrument=Python Scientific Data Stack"""

if __name__ == "__main__":
    input_file = "temp_celsius_k_input.csv"
    output_file = "temp_kelvin_output.csv"

    input_data = read_csv(input_file)
    convert_to_kelvin(input_data)
    write_csv(input_data, output_file)

    print(f"=== INPUT FDO (FAIR metadata) ===\n{generate_fdo_metadata(input_file, 'Celsius', 'Kelvin')}")
    print(f"=== OUTPUT FDO (FAIR metadata) ===\n{generate_fdo_metadata(output_file,
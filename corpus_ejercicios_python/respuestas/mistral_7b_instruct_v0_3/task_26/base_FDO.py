import csv
import os
from typing import List

def read_csv(file_path: str) -> List[List[str]]:
    with open(file_path, 'r') as csvfile:
        reader = csv.reader(csvfile)
        data = list(reader)
        data.pop(0)  # Remove the header row
    return data

def write_csv(data: List[List[str]], file_path: str):
    with open(file_path, 'w', newline='') as csvfile:
        writer = csv.writer(csvfile)
        writer.writerows(data)

def calculate_situps_per_pulse(data: List[List[str]]) -> List[List[str]]:
    for row in data:
        row.append(float(row[4]) / float(row[5]))
    return data

def generate_fdo(file_path: str, is_input: bool) -> str:
    content = f"""conformsTo: RO-Crate 1.1 (FAIR Digital Object / Research Object)
identifier (PID): https://scikit-learn.org/stable/datasets/toy_dataset.html#{os.path.basename(file_path).replace('.csv', '')}
license: https://creativecommons.org/licenses/by/4.0/
name: Task 26 ({( "INPUT" if is_input else "OUTPUT" )}) - feature_engineering
description: Add a column 'situps_per_pulse' equal to the 'Situps' column divided by the 'Pulse' column. Keep all original columns.
creator: German (UPM)
keywords: FAIR Digital Objects, Research Object, LLM Benchmark, Code Generation, physiology, feature_engineering
scientific context: physiology / feature_engineering
domain metadata: {"dataset": "Linnerud (scikit-learn)"}
file: {file_path}
  encodingFormat: text/csv
  contentSize: {os.path.getsize(file_path)} bytes
  variables: {", ".join(data[0])}
  shape: {str(len(data))} rows x {len(data[0])} cols
  numericColumns: {", ".join(data[0][:6])}
  hasMissingValues: False
{f"provenance (CreateAction): input={os.path.basename(file_path.replace('_input.csv', '_ratio.csv'))}; output={os.path.basename(file_path)}; instrument=Python Scientific Data Stack"}"""
    return content

if __name__ == "__main__":
    input_file = "linnerud_input.csv"
    output_file = "linnerud_ratio.csv"

    data = read_csv(input_file)
    data = calculate_situps_per_pulse(data)
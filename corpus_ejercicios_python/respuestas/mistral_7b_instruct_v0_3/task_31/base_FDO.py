import csv
import os
from typing import List

def read_csv(file_path: str) -> List[List[str]]:
    with open(file_path, 'r') as file:
        reader = csv.reader(file)
        header = next(reader)
        data = [row for row in reader]
    return data

def write_csv(data: List[List[str]], file_path: str):
    with open(file_path, 'w', newline='') as file:
        writer = csv.writer(file)
        writer.writerows(data)

def calculate_tip_pct(data: List[List[str]]) -> List[List[str]]:
    for row in data:
        tip_pct = round(float(row[2]) / float(row[0]), 6)
        row.append(tip_pct)
    return data

def generate_fdo_metadata(file_name: str, shape: tuple, numeric_columns: List[str], categorical_columns: List[str], has_missing_values: bool) -> str:
    variables = ', '.join(shape[1])
    numeric_variables = ', '.join(numeric_columns)
    categorical_variables = ', '.join(categorical_columns)

    metadata = f"""conformsTo: RO-Crate 1.1 (FAIR Digital Object / Research Object)
identifier (PID): https://doi.org/10.1201/b19708
license: https://creativecommons.org/licenses/by/4.0/
name: Task 31 - feature_engineering
description: Add a column 'tip_pct' equal to 'tip' divided by 'total_bill'. Keep all original columns.
creator: German (UPM)
keywords: FAIR Digital Objects, Research Object, LLM Benchmark, Code Generation, hospitality, feature_engineering
scientific context: hospitality / feature_engineering
domain metadata: {"op": "ratio"}
file: {file_name}
  encodingFormat: text/csv
  contentSize: {len(data) * len(data[0])} bytes
  variables: {variables}
  shape: {shape[0]} rows x {shape[1][0]} cols
  numericColumns: {numeric_variables}
  categoricalColumns: {categorical_variables}
  hasMissingValues: {str(has_missing_values).lower()}
"""
    return metadata

if __name__ == "__main__":
    input_file = "tips_ratio_input.csv"
    output_file = "tips_pct.csv"

    input_data = read_csv(input_file)
    output_data = calculate_tip_pct(input_data)

    write_csv(output_data, output_file)

    input_shape = (len(input_data), len(input_data[0]))
    input
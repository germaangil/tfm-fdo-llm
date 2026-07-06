import csv
import os
from typing import Dict

def read_csv(file_path: str) -> list:
    with open(file_path, 'r') as file:
        reader = csv.reader(file)
        header = next(reader)
        data = [row for row in reader]
        return data[1:]

def process_data(data: list) -> Dict[str, float]:
    day_tip_dict = {}
    for row in data:
        day = row[4]
        tip = row[2]
        if day not in day_tip_dict:
            day_tip_dict[day] = float(tip)
        else:
            day_tip_dict[day] += float(tip)
    return day_tip_dict

def write_csv(data: Dict[str, float], file_path: str):
    with open(file_path, 'w', newline='') as file:
        writer = csv.writer(file)
        writer.writerow(['day', 'tip'])
        for key, value in data.items():
            writer.writerow([key, value])

def generate_fdo(file_name: str, file_size: int, variables: list, shape: tuple, numeric_columns: list, categorical_columns: list, has_missing_values: bool) -> str:
    fdo = f"""\
conformsTo: RO-Crate 1.1 (FAIR Digital Object / Research Object)
identifier (PID): https://doi.org/10.1201/b19708
license: https://creativecommons.org/licenses/by/4.0/
name: Task 30 ({file_name}) - aggregation
description: Group by '{", ".join(variables)}' and compute the mean of the '{", ".join(numeric_columns)}' column per {", ".join(categorical_columns)}. Output columns: {", ".join(variables)}.
creator: German (UPM)
keywords: FAIR Digital Objects, Research Object, LLM Benchmark, Code Generation, hospitality, aggregation
scientific context: hospitality / aggregation
domain metadata: {"dataset": "Tips (Bryant & Smith 1995)"}
file: {file_name}
  encodingFormat: text/csv
  contentSize: {file_size} bytes
  variables: {", ".join(variables)}
  shape: {shape[0]} rows x {shape[1]} cols
  numericColumns: {", ".join(numeric_columns)}
  categoricalColumns: {", ".join(categorical_columns)}
  hasMissingValues: {str(has_missing_values).lower()}
"""
    return fdo

def main():
    input_file = "tips_agg_input.csv"
    output_file = "tips_by_day.csv"

    data = read_csv(input_file)
    day_
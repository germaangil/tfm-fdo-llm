import csv
import numpy as np
from typing import Dict

def compute_stats(data: list, column: str) -> Dict:
    n = len(data)
    mean = sum(data) / n
    std = np.std(data, ddof=1)
    min_val = min(data)
    max_val = max(data)
    return {"mean": mean, "std": std, "min": min_val, "max": max_val}

def write_fdo_metadata(file_name: str, content_size: int, variables: list, shape: tuple, numeric_columns: list, categorical_columns: list, has_missing_values: bool) -> Dict:
    return {
        "encodingFormat": "text/csv",
        "contentSize": content_size,
        "variables": variables,
        "shape": shape,
        "numericColumns": numeric_columns,
        "categoricalColumns": categorical_columns,
        "hasMissingValues": has_missing_values
    }

def write_output_file(output_file_name: str, data: list):
    with open(output_file_name, 'w', newline='') as f:
        writer = csv.writer(f)
        writer.writerow(["column", "mean", "std", "min", "max"])
        for row in data:
            writer.writerow(list(row.values()))

def main():
    with open("bcancer_input.csv", 'r') as f:
        reader = csv.reader(f)
        header = next(reader)
        data = [row for row in reader]
        data = [list(map(float, row)) for row in data]

    input_stats = {column: compute_stats(row[1:], header[i]) for i, column in enumerate(header[1:])}

    input_fdo = {
        "conformsTo": "RO-Crate 1.1 (FAIR Digital Object / Research Object)",
        "identifier": "https://doi.org/10.24432/C5DW2B",
        "license": "https://creativecommons.org/licenses/by/4.0/",
        "name": "Task 24 (INPUT) - descriptive_stats",
        "description": "For each column compute its mean, standard deviation (sample, ddof=1), minimum and maximum. Output one row per input column with columns: column, mean, std, min, max.",
        "creator": "German (UPM)",
        "keywords": "FAIR Digital Objects, Research Object, LLM Benchmark, Code Generation, health, descriptive_stats",
        "scientific context": "health / descriptive_stats",
        "domain metadata": {"dataset": "Breast Cancer Wisconsin (UCI)"},
        "file": "bcancer_input.csv",
        "encodingFormat": "text
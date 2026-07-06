import csv
import os
from typing import Dict

def read_csv(file_name: str) -> list:
    with open(file_name, 'r') as f:
        reader = csv.reader(f)
        header = next(reader)
        data = [row for row in reader]

    shape = (len(data), len(header))
    columns = header

    return {"shape": shape, "columns": columns, "data": data}

def merge_data(data1: dict, data2: dict) -> dict:
    merged_data = {**data1["data"], **data2["data"]}
    merged_columns = data1["columns"] + data2["columns"]

    return {
        "shape": (len(merged_data), len(merged_columns)),
        "columns": merged_columns,
        "data": merged_data
    }

def write_csv(file_name: str, data: dict):
    with open(file_name, 'w', newline='') as f:
        writer = csv.writer(f)
        writer.writerows(data["data"])

def generate_fair_metadata(file_name: str, data: dict) -> Dict:
    return {
        "conformsTo": "RO-Crate 1.1 (FAIR Digital Object / Research Object)",
        "identifier": f"https://data.worldbank.org/{file_name}",
        "license": "https://creativecommons.org/licenses/by/4.0/",
        "name": f"Task 9 ({file_name.replace('_', ' ')}) - dataset_union",
        "description": f"Perform an inner relational join between '{file_name.replace('_', ' ')}_names.csv' and '{file_name.replace('_', ' ')}_codes.csv' using 'code' as the shared common key.",
        "creator": "German (UPM)",
        "keywords": f"FAIR Digital Objects, Research Object, LLM Benchmark, Code Generation, macroeconomics, dataset_union",
        "scientific context": "macroeconomics / dataset_union",
        "domain metadata": {"join_key": "code", "join_type": "inner"},
        "file": {
            file_name: {
                "encodingFormat": "text/csv",
                "contentSize": len(str(data)),
                "variables": data["columns"],
                "shape": data["shape"],
                "numericColumns": data["numeric_columns"],
                "categoricalColumns": data["categorical_columns"],
                "hasMissingValues": data["has_missing_values"]
            }
        }
    }

# Read input files
world_gdp_names = read_csv("world_gdp_names.csv")
world_gdp_codes = read_csv("world_gdp_codes.csv")

# Merge data
merged_data = merge_data(world_gdp_names, world
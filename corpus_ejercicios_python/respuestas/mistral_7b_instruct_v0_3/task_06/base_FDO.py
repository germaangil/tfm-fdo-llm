import csv
import os
from typing import Dict

def read_csv(file_path: str) -> list:
    with open(file_path, 'r') as csvfile:
        reader = csv.reader(csvfile)
        header = next(reader)
        data = [row for row in reader]
    return data

def write_csv(data: list, file_path: str):
    with open(file_path, 'w', newline='') as csvfile:
        writer = csv.writer(csvfile)
        writer.writerows(data)

def generate_fair_metadata(file_name: str, is_input: bool) -> Dict:
    metadata = {
        "conformsTo": "RO-Crate 1.1 (FAIR Digital Object / Research Object)",
        "identifier (PID)": f"https://data.worldbank.org/indicator/{file_name.split('.')[0]}",
        "license": "https://creativecommons.org/licenses/by/4.0/",
        "name": f"Task 6 {('INPUT' if is_input else 'OUTPUT')} - spatial_aggregation",
        "description": "Aggregate the country-level real GDP metrics from the World Bank dataset into a single total sum.",
        "creator": "German (UPM)",
        "keywords": "FAIR Digital Objects, Research Object, LLM Benchmark, Code Generation, macroeconomics, spatial_aggregation",
        "scientific context": "macroeconomics / spatial_aggregation",
        "domain metadata": {"year": 2016}
    }

    if is_input:
        metadata["file"] = {
            "encodingFormat": "text/csv",
            "contentSize": os.path.getsize(file_name),
            "variables": ", ".join(data[0]),
            "shape": f"{len(data)} rows x {len(data[0])} cols",
            "numericColumns": "gdp_usd",
            "categoricalColumns": ", ".join(["country", "scope"]),
            "hasMissingValues": "False"
        }
    else:
        metadata["file"] = {
            "encodingFormat": "text/csv",
            "contentSize": os.path.getsize(file_name),
            "variables": "scope, gdp_usd",
            "shape": "1 rows x 2 cols",
            "numericColumns": "gdp_usd",
            "categoricalColumns": "scope",
            "hasMissingValues": "False"
        }

    if not is_input:
        metadata["provenance (CreateAction)"] = f"input={file_name}; output={file_name.replace('input', 'total')}; instrument=Python Scientific Data Stack"

    return metadata

input_data = read_csv('world_gdp_input.csv')
output_data = [input
import csv
import sys
from typing import Dict

def read_csv(file_path: str) -> list:
    with open(file_path, 'r') as file:
        reader = csv.reader(file)
        header = next(reader)
        data = [row for row in reader]

    return data

def write_csv(data: list, file_path: str):
    with open(file_path, 'w', newline='') as file:
        writer = csv.writer(file)
        writer.writerows(data[1:])  # Skip the header row

def generate_fair_metadata(file_name: str, data: list) -> Dict:
    shape = (len(data), len(data[0]))
    numeric_columns = ['gdp_usd']
    categorical_columns = ['country']
    has_missing_values = False

    return {
        "conformsTo": "RO-Crate 1.1 (FAIR Digital Object / Research Object)",
        "identifier (PID)": f"https://data.worldbank.org/indicator/NY.GDP.MKTP.CD",
        "license": "https://creativecommons.org/licenses/by/4.0/",
        "name": f"Task 11 ({file_name.split('_')[1].capitalize()} - ranking)",
        "description": f"Sort the countries by 'gdp_usd' in descending order and keep only the top 5 rows.",
        "creator": "German (UPM)",
        "keywords": f"FAIR Digital Objects, Research Object, LLM Benchmark, Code Generation, macroeconomics, ranking",
        "scientific context": "macroeconomics / ranking",
        "domain metadata": {"operation": "top_n", "n": 5},
        "file": file_name,
        "encodingFormat": "text/csv",
        "contentSize": len(data) * len(data[0]) * 10,  # Approximate size in bytes
        "variables": categorical_columns + numeric_columns,
        "shape": shape,
        "numericColumns": numeric_columns,
        "categoricalColumns": categorical_columns,
        "hasMissingValues": has_missing_values
    }

def main():
    input_file = "gdp_ranking_input.csv"
    output_file = "gdp_top5_output.csv"

    data = read_csv(input_file)
    data.sort(key=lambda row: float(row[1]), reverse=True)
    data = data[:5]

    write_csv(data, output_file)
    print(f"Wrote {output_file}")

    input_metadata = generate_fair_metadata(input_file, data)
    output_metadata = generate_fair_metadata(output_file, data)

    print(f"Generated FAIR metadata for {input_file}")
    print(input_metadata
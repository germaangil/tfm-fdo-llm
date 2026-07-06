import csv
import os
from typing import Dict

def melt_data(data: list) -> list:
    melted_data = []
    species, *measurements = data[0]
    for row in data[1:]:
        for i, measurement in enumerate(measurements):
            melted_data.append([species, measurement, row[i]])
    return melted_data

def generate_fdo(file_name: str, shape: tuple, variables: list, numeric_columns: list, categorical_columns: list, has_missing_values: bool) -> Dict:
    return {
        "conformsTo": "RO-Crate 1.1 (FAIR Digital Object / Research Object)",
        "identifier (PID)": f"https://doi.org/10.24432/C{os.path.commonprefix(['' + str(i) for i in file_name])}",
        "license": "https://creativecommons.org/licenses/by/4.0/",
        "name": f"Task 38 ({os.path.basename(file_name)} - melt)",
        "description": f"Melt the four measurement columns (sepal_length, sepal_width, petal_length, petal_width) into long format keeping '{species}' as id, with a 'measurement' column and a 'value' column.",
        "creator": "German (UPM)",
        "keywords": f"FAIR Digital Objects, Research Object, LLM Benchmark, Code Generation, biology, melt",
        "scientific context": "biology / melt",
        "domain metadata": {"reshape": "wide_to_long"},
        "file": file_name,
        "encodingFormat": "text/csv",
        "contentSize": os.path.getsize(file_name),
        "variables": variables,
        "shape": shape,
        "numericColumns": numeric_columns,
        "categoricalColumns": categorical_columns,
        "hasMissingValues": has_missing_values
    }

def main():
    with open('iris_melt_input.csv', 'r') as input_file:
        reader = csv.reader(input_file)
        data = list(reader)

    data = melt_data(data)
    with open('iris_long.csv', 'w', newline='') as output_file:
        writer = csv.writer(output_file)
        writer.writerows(data)

    input_fdo = generate_fdo('iris_melt_input.csv', (20, 5), ['sepal_length', 'sepal_width', 'petal_length', 'petal_width', 'species'], ['sepal_length', 'sepal_width', 'petal_length', 'petal_width'], ['species'], False)
    output_fdo = generate_fdo
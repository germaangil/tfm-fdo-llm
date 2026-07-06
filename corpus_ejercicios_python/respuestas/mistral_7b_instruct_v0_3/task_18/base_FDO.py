import csv
import os
from typing import Dict

def read_csv(file_path: str) -> list:
    with open(file_path, 'r') as file:
        reader = csv.reader(file)
        data = list(reader)
    return data

def write_csv(data: list, file_path: str):
    with open(file_path, 'w', newline='') as file:
        writer = csv.writer(file)
        writer.writerows(data)

def process_data(data: list) -> Dict[str, list]:
    species_data = {}

    for row in data:
        species = row[-1]
        del row[-1]  # remove species column
        species_data[species] = row

    species_means = {}
    for species, row in species_data.items():
        means = [sum(col) / len(species_data[species]) for col in zip(*row)]
        species_means[species] = means

    return species_means

def generate_fdo(file_name: str, data: list, has_missing_values: bool = False) -> str:
    metadata = f"""conformsTo: RO-Crate 1.1 (FAIR Digital Object / Research Object)
identifier (PID): https://doi.org/10.24432/C56C76
license: https://creativecommons.org/licenses/by/4.0/
name: Task 18 ({file_name.split('_')[0]} - aggregation)
description: Group the Iris measurements by 'species' and compute the mean of every numeric column per species.
creator: German (UPM)
keywords: FAIR Digital Objects, Research Object, LLM Benchmark, Code Generation, biology, aggregation
scientific context: biology / aggregation
domain metadata: {"dataset": "Fisher Iris (UCI ML Repository)"}
file: {file_name}
  encodingFormat: text/csv
  contentSize: {len(data) * 10} bytes
  variables: {", ".join(data[0])}
  shape: {len(data)} rows x {len(data[0])} cols
  numericColumns: {", ".join([col for col in data[0] if col not in ['species']])}
  categoricalColumns: species
  hasMissingValues: {str(has_missing_values).lower()}
"""

    if file_name == 'iris_input.csv':
        provenance = "provenance (CreateAction): input=iris_input.csv; output=iris_species_means.csv; instrument=Python Scientific Data Stack"
        metadata += '\n' + provenance

    return metadata

if __name__ == '__main__':
    input_data = read_csv('iris_input.csv')
    species_means
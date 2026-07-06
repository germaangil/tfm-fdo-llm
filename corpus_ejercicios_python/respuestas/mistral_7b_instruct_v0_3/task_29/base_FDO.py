import csv
import os
from typing import List

def read_csv(file_name: str) -> List[List[str]]:
    with open(file_name, 'r') as csvfile:
        reader = csv.reader(csvfile)
        header = next(reader)
        data = [row for row in reader]
    return data

def write_csv(data: List[List[str]], file_name: str):
    with open(file_name, 'w', newline='') as csvfile:
        writer = csv.writer(csvfile)
        writer.writerows(data)

def sort_and_select_top_n(data: List[List[str]], n: int) -> List[List[str]]:
    sorted_data = sorted(data, key=lambda x: float(x[2]), reverse=True)
    return sorted_data[:n]

def main():
    input_file = "planets_rank_input.csv"
    output_file = "planets_top10.csv"
    n = 10

    data = read_csv(input_file)
    top_n_data = sort_and_select_top_n(data, n)

    write_csv(top_n_data, output_file)

    # FAIR metadata for the output file
    output_metadata = """\
conformsTo: RO-Crate 1.1 (FAIR Digital Object / Research Object)
identifier (PID): https://exoplanetarchive.ipac.caltech.edu/
license: https://creativecommons.org/licenses/by/4.0/
name: Task 29 (OUTPUT) - ranking
description: Sort the rows by 'orbital_period' in descending order and keep the top 10 rows.
creator: German (UPM)
keywords: FAIR Digital Objects, Research Object, LLM Benchmark, Code Generation, astronomy, ranking
scientific context: astronomy / ranking
domain metadata: {"op": "top_n", "n": {}}
file: {}
  encodingFormat: text/csv
  contentSize: {} bytes
  variables: method, number, orbital_period, mass, distance, year
  shape: {} rows x {} cols
  numericColumns: number, orbital_period, mass, distance, year
  categoricalColumns: method
  hasMissingValues: True
provenance (CreateAction): input={}, output={}, instrument=Python Scientific Data Stack
""".format(n, output_file, os.path.getsize(output_file), len(top_n_data[0]), len(top_n_data[0]), input_file)

    with open(output_file + ".fdo", "w") as fdo_file:
        fdo_file.write(output_metadata)

if __name__ == "__main__":
    main()
import csv
import os
from typing import List

def read_csv(file_path: str) -> List[List[str]]:
    with open(file_path, 'r') as csvfile:
        reader = csv.reader(csvfile)
        data = list(reader)
        data = data[1:]  # Remove header row
        return data

def write_csv(data: List[List[str]], file_path: str):
    with open(file_path, 'w', newline='') as csvfile:
        writer = csv.writer(csvfile)
        writer.writerows(data)

def pivot_table(data: List[List[str]]) -> List[List[str]]:
    years = set()
    months = set()

    for row in data:
        years.add(row[0])
        months.add(row[1])

    years_list = list(years)
    months_list = sorted(list(months))

    pivot_table = [[0] * len(months_list) for _ in years_list]

    for row in data:
        pivot_table[int(row[0]) - 1][months_list.index(row[1])] = row[2]

    return pivot_table

def generate_fdo(input_file: str, output_file: str) -> str:
    input_fdo = """\
conformsTo: RO-Crate 1.1 (FAIR Digital Object / Research Object)
identifier (PID): https://www.kaggle.com/datasets/rakannimer/air-passengers
license: https://creativecommons.org/licenses/by/4.0/
name: Task 22 (INPUT) - reshape
description: Pivot the long table (year, month, passengers) into a wide table with one row per 'year' and one column per 'month', using 'passengers' as values.
creator: German (UPM)
keywords: FAIR Digital Objects, Research Object, LLM Benchmark, Code Generation, transportation, reshape
scientific context: transportation / reshape
domain metadata: {"reshape": "long_to_wide"}
file: {}
  encodingFormat: text/csv
  contentSize: {} bytes
  variables: year, month, passengers
  shape: {} rows x {} cols
  numericColumns: year, passengers
  categoricalColumns: month
  hasMissingValues: False
""".format(input_file, os.path.getsize(input_file), *csv.reader([input_file]).next()[0])

    output_fdo = """\
conformsTo: RO-Crate 1.1 (FAIR Digital Object / Research Object)
identifier (PID): https://www.kaggle.com/datasets/rakannimer/air-passengers
license: https://creativecommons.org/licenses/by/4.
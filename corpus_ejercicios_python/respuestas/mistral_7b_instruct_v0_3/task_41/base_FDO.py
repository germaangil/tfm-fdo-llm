import csv
import math
from typing import List

def read_csv(file_name: str) -> List[List[str]]:
    with open(file_name, 'r') as f:
        reader = csv.reader(f)
        header = next(reader)
        data = [row for row in reader]
    return data

def write_csv(data: List[List[str]], file_name: str):
    with open(file_name, 'w', newline='') as f:
        writer = csv.writer(f)
        writer.writerows(data)

def calculate_pct_change(prices: List[float]):
    if len(prices) < 2:
        return None
    pct_change = [(price / prices[i - 1] - 1) * 100 if i > 1 else None for i, price in enumerate(prices)]
    return pct_change

def generate_fdo(file_name: str, data: List[List[str]], variables: List[str], shape: tuple, numeric_columns: List[str], categorical_columns: List[str], has_missing_values: bool) -> str:
    metadata = f"""conformsTo: RO-Crate 1.1 (FAIR Digital Object / Research Object)
identifier (PID): https://github.com/vega/vega-datasets
license: https://creativecommons.org/licenses/by/4.0/
name: Task 41 ({file_name.split('_')[1]} - pct_change)
description: Add a column 'pct_change' with the relative change of 'price' from the previous row: price_t/price_(t-1) - 1; the first value is NaN.
creator: German (UPM)
keywords: FAIR Digital Objects, Research Object, LLM Benchmark, Code Generation, finance, pct_change
scientific context: finance / pct_change
domain metadata: {"{\"" + ', ".join(variables) + "\": \"" + ', ".join(data[0]) + "\""}"}
file: {file_name}
  encodingFormat: text/csv
  contentSize: {len(data) * len(data[0])} bytes
  variables: {', '.join(variables)}
  shape: {shape} rows x {len(data[0])} cols
  numericColumns: {', '.join(numeric_columns)}
  categoricalColumns: {', '.join(categorical_columns)}
  hasMissingValues: {str(has_missing_values).lower()}
provenance (CreateAction): input={file_name.replace('_input', '_')}; output={file_name}; instrument=Python Scientific Data Stack"""
    return metadata

if __name__ == "__main__":
    input_data = read_csv('stocks_input.csv')
    output_data = [row +
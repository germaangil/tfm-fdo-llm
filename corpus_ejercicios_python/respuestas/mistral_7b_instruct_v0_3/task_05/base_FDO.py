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
        writer.writerows(data[1:])

def aggregate_data(data: list) -> Dict[str, float]:
    continent_gdp = {'Africa': 0, 'America': 0, 'Asia': 0, 'Europe': 0, 'Oceania': 0}
    for row in data:
        continent = row[1]
        gdp = row[2]
        continent_gdp[continent] += float(gdp)
    return continent_gdp

def generate_fdo(file_name: str, data: list, is_input: bool) -> str:
    metadata = f"""conformsTo: RO-Crate 1.1 (FAIR Digital Object / Research Object)
identifier (PID): https://data.worldbank.org/
license: https://creativecommons.org/licenses/by/4.0/
name: Task 5 {"" if is_input else "OUTPUT"} - spatial_aggregation
description: Aggregate country-level GDP statistics up to their continent (the 'region' column), summing 'gdp_value' for each region.
creator: German (UPM)
keywords: FAIR Digital Objects, Research Object, LLM Benchmark, Code Generation, macroeconomics, spatial_aggregation
scientific context: macroeconomics / spatial_aggregation
domain metadata: {"metric": "GDP_by_continent", "region_source": "country_converter ISO3->continent (Stadler 2017, JOSS)"}
file: {file_name}
  encodingFormat: text/csv
  contentSize: {len(data) * 6} bytes
  variables: {", ".join(data[0])}
  shape: {len(data)} rows x {len(data[0])} cols
  numericColumns: gdp_value
  categoricalColumns: {", ".join(data[0][:2])}
  hasMissingValues: False
{"" if is_input else f"provenance (CreateAction): input={file_name}; output={os.path.splitext(file_name)[0]}_real.csv; instrument=Python Scientific Data Stack\n"}"""
    return metadata

if __name__ == "__main__":
    input_file = "gdp_regiones_raw.csv"
    output_file = "gdp_continentes_real.csv"

    data
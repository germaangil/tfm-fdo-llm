import csv
import datetime
import math
import os
from urllib.parse import urljoin

def interpolate(data, time_index, value_index):
    new_data = data.copy()
    for i in range(1, len(data) - 1):
        if math.isnan(data[i][value_index]):
            time_diff = (data[i + 1][time_index] - data[i - 1][time_index]) / 2
            new_data[i][value_index] = data[i - 1][value_index] + (time_diff * (data[i + 1][value_index] - data[i - 1][value_index]))
    return new_data

def generate_fdo(file_name, content_size, variables, shape, numeric_columns, categorical_columns, has_missing_values):
    return {
        "conformsTo": "RO-Crate 1.1 (FAIR Digital Object / Research Object)",
        "identifier": f"https://doi.org/10.1175/1520-0477(1996)077<0437:TNYRP>2.0.CO;2",
        "license": "https://creativecommons.org/licenses/by/4.0/",
        "name": f"Task 8 ({'INPUT' if file_name == 'noaa_missing_telemetry.csv' else 'OUTPUT'}) - interpolation",
        "description": "The input time series contains missing values (NaN) in the telemetry data. Impute these gaps using standard linear interpolation.",
        "creator": "German (UPM)",
        "keywords": "FAIR Digital Objects, Research Object, LLM Benchmark, Code Generation, climatology, interpolation",
        "scientific context": "climatology / interpolation",
        "domain metadata": {"method": "linear"},
        "file": file_name,
        "encodingFormat": "text/csv",
        "contentSize": content_size,
        "variables": variables,
        "shape": shape,
        "numericColumns": numeric_columns,
        "categoricalColumns": categorical_columns,
        "hasMissingValues": has_missing_values
    }

input_file = 'noaa_missing_telemetry.csv'
output_file = 'noaa_interpolated_telemetry.csv'

with open(input_file, 'r') as input_csv, open(output_file, 'w', newline='') as output_csv:
    reader = csv.reader(input_csv)
    header = next(reader)
    data = [row for row in reader]
    data = list(map(lambda row: list(map(float, row)), data))
    data = interpolate(data, 0, 1)

    writer = csv.writer(output_csv)
    writer.writerow(header)
    writer.writer
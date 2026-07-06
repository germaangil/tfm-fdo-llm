import csv
import os
from urllib.parse import urljoin

# Read the input file
input_file = 'mpg_agg_input.csv'
input_data = []
with open(input_file, 'r') as f:
    reader = csv.reader(f)
    header = next(reader)
    shape = (len(list(reader)), len(header))
    columns = header
    for row in reader:
        input_data.append(row)

# Process the data and write the output file
output_data = [['origin', 'mpg']]
origin_mpg = {}
for row in input_data:
    origin = row[1]
    mpg = float(row[0])
    if origin not in origin_mpg:
        origin_mpg[origin] = []
    origin_mpg[origin].append(mpg)

for origin, mpg_list in origin_mpg.items():
    avg_mpg = sum(mpg_list) / len(mpg_list)
    output_data.append([origin, avg_mpg])

with open('mpg_by_origin.csv', 'w', newline='') as f:
    writer = csv.writer(f)
    writer.writerows(output_data)

# Generate the FAIR metadata for both input and output files
input_fdo = {
    'conformsTo': 'RO-Crate 1.1 (FAIR Digital Object / Research Object)',
    'identifier': {'PID': 'https://doi.org/10.24432/C5859H'},
    'license': 'https://creativecommons.org/licenses/by/4.0/',
    'name': 'Task 33 (INPUT) - aggregation',
    'description': 'Group by \'origin\' and compute the mean \'mpg\' per origin. Output columns: origin, mpg.',
    'creator': 'German (UPM)',
    'keywords': ['FAIR Digital Objects', 'Research Object', 'LLM Benchmark', 'Code Generation', 'automotive', 'aggregation'],
    'scientific context': 'automotive / aggregation',
    'domain metadata': {'dataset': 'Auto MPG (UCI)'},
    'file': {
        input_file: {
            'encodingFormat': 'text/csv',
            'contentSize': os.path.getsize(input_file),
            'variables': ', '.join(columns),
            'shape': f'{shape[0]} rows x {shape[1]} cols',
            'numericColumns': 'mpg',
            'categoricalColumns': ', '.join(columns[1:]),
            'hasMissingValues': 'False'
        }
    }
}

output_fdo = {
    'conformsTo': 'RO-Crate 1.1 (FAIR Digital Object / Research Object)',
    'identifier': {'PID
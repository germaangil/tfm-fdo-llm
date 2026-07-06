import csv
import os
from urllib.parse import urljoin

# Read input file
input_file = 'sunspots_input.csv'
output_file = 'sunspots_diff.csv'

input_data = {}
with open(input_file, 'r') as f:
    reader = csv.reader(f)
    next(reader)  # Skip header
    input_data['shape'] = (len(list(reader)), 2)
    input_data['columns'] = ['YEAR', 'SUNACTIVITY']
    input_data['data'] = list(reader)

# Calculate differences and add new column
input_data['data'].insert(0, next(input_data['data']))  # Add first row with NaN
for i, row in enumerate(input_data['data'][1:]):
    input_data['data'][i] = [row[0], row[1], row[1] - input_data['data'][i-1][1]]

# Write output file
with open(output_file, 'w', newline='') as f:
    writer = csv.writer(f)
    writer.writerows(input_data['data'])

# Generate FAIR metadata for input and output files
input_metadata = {
    'conformsTo': 'RO-Crate 1.1 (FAIR Digital Object / Research Object)',
    'identifier': 'https://www.sidc.be/SILSO/',
    'license': 'https://creativecommons.org/licenses/by/4.0/',
    'name': 'Task 40 (INPUT) - diff',
    'description': 'Add a column \'diff\' with the year-over-year difference of \'SUNACTIVITY\'; the first value is NaN.',
    'creator': 'German (UPM)',
    'keywords': 'FAIR Digital Objects, Research Object, LLM Benchmark, Code Generation, solar_physics, diff',
    'scientific context': 'solar_physics / diff',
    'domain metadata': {'dataset': 'Sunspots (SIDC)'}}

output_metadata = {
    'conformsTo': 'RO-Crate 1.1 (FAIR Digital Object / Research Object)',
    'identifier': 'https://www.sidc.be/SILSO/',
    'license': 'https://creativecommons.org/licenses/by/4.0/',
    'name': 'Task 40 (OUTPUT) - diff',
    'description': 'Add a column \'diff\' with the year-over-year difference of \'SUNACTIVITY\'; the first value is NaN.',
    'creator': 'German (UPM)',
    'keywords': 'FAIR Digital Objects, Research Object, LLM Benchmark, Code Generation, solar_physics, diff',
    'scientific context': 'solar_physics /
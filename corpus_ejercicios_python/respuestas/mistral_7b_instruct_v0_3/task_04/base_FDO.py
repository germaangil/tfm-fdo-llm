import csv
import os
from collections import defaultdict

# Read input file
input_file = 'temp_mensual_input.csv'
data = []
with open(input_file, 'r') as f:
    reader = csv.reader(f)
    next(reader)  # Skip header
    for row in reader:
        data.append(row)

# Process data to calculate yearly mean temperature
year_data = defaultdict(list)
for row in data:
    year, temperature = row
    year_data[year].append(float(temperature))

yearly_temperature = {}
for year, values in year_data.items():
    yearly_temperature[year] = sum(values) / len(values)

# Write output file
output_file = 'temp_anual_real.csv'
with open(output_file, 'w', newline='') as f:
    writer = csv.writer(f)
    writer.writerow(['year', 'temperature'])
    for year, temperature in yearly_temperature.items():
        writer.writerow([year, temperature])

# Generate FAIR metadata for both input and output files
input_metadata = {
    'conformsTo': 'RO-Crate 1.1 (FAIR Digital Object / Research Object)',
    'identifier (PID)': 'https://github.com/jbrownlee/Datasets',
    'license': 'https://creativecommons.org/licenses/by/4.0/',
    'name': 'Task 4 (INPUT) - temporal_aggregation',
    'description': 'Downsample the monthly temperature climate series into annual buckets, calculating the yearly mean value.',
    'creator': 'German (UPM)',
    'keywords': ['FAIR Digital Objects', 'Research Object', 'LLM Benchmark', 'Code Generation', 'climatology', 'temporal_aggregation'],
    'scientific context': 'climatology / temporal_aggregation',
    'domain metadata': {'origin': 'historical_series'},
    'file': {
        input_file: {
            'encodingFormat': 'text/csv',
            'contentSize': os.path.getsize(input_file),
            'variables': 'date, temperature',
            'shape': f'{len(data)} rows x 2 cols',
            'numericColumns': 'temperature',
            'categoricalColumns': 'date',
            'hasMissingValues': 'False'
        }
    }
}

output_metadata = {
    'conformsTo': 'RO-Crate 1.1 (FAIR Digital Object / Research Object)',
    'identifier (PID)': 'https://github.com/jbrownlee/Datasets',
    'license': 'https://creativecommons.org/licenses/by/4.0/',
    'name': 'Task 4 (OUTPUT) - temporal_aggregation',
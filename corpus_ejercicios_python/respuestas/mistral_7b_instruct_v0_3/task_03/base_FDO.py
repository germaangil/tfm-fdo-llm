import csv
import os
from collections import defaultdict

# Read input file
input_file = 'temp_diaria_real.csv'
data = []
with open(input_file, 'r') as f:
    reader = csv.reader(f)
    next(reader)  # Skip header
    data = list(reader)

# Aggregate data into monthly averages
monthly_data = defaultdict(lambda: [0.0, 0])
for row in data:
    year, month = row[0].split('-')
    day = int(row[0].split('-')[-1])
    temperature = float(row[1])
    monthly_data[f'{year}-{month}'][0] += day
    monthly_data[f'{year}-{month}'][1] += temperature

# Calculate monthly averages
output_data = []
for month, (total_days, total_temperature) in monthly_data.items():
    average = total_temperature / total_days
    output_data.append(f'{month}, {average}')

# Write output file
output_file = 'temp_mensual_real.csv'
with open(output_file, 'w', newline='') as f:
    writer = csv.writer(f)
    writer.writerow(['date', 'temperature'])
    writer.writerows(output_data)

# Generate FAIR metadata for both input and output files
input_metadata = {
    'conformsTo': 'RO-Crate 1.1 (FAIR Digital Object / Research Object)',
    'identifier (PID)': 'https://github.com/jbrownlee/Datasets',
    'license': 'https://creativecommons.org/licenses/by/4.0/',
    'name': 'Task 3 (INPUT) - temporal_aggregation',
    'description': 'Aggregate the daily real temperature records into monthly averages.',
    'creator': 'German (UPM)',
    'keywords': ['FAIR Digital Objects', 'Research Object', 'LLM Benchmark', 'Code Generation', 'climatology', 'temporal_aggregation'],
    'scientific context': 'climatology / temporal_aggregation',
    'domain metadata': {'variable': 'daily_min_temperature'},
    'file': input_file,
    'encodingFormat': 'text/csv',
    'contentSize': os.path.getsize(input_file),
    'variables': ['date', 'temperature'],
    'shape': (len(data), 2),
    'numericColumns': 'temperature',
    'categoricalColumns': 'date',
    'hasMissingValues': 'False'
}

output_metadata = input_metadata.copy()
output_metadata['file'] = output_file
output_metadata['provenance (CreateAction)'] = f'input={input_file}; output={output_file}; instrument
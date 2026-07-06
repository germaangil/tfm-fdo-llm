import csv
import os
from urllib.parse import urljoin

# Read input file
input_file = 'temp_dates_input.csv'
data = []
with open(input_file, 'r') as f:
    reader = csv.reader(f)
    header = next(reader)
    for row in reader:
        data.append(row)

# Extract year, month, and day from the 'date' column
for i, row in enumerate(data):
    year, month, day = map(int, row[0].split('-'))
    data[i] += [year, month, day]

# Write output file
output_file = 'temp_dates_features.csv'
with open(output_file, 'w', newline='') as f:
    writer = csv.writer(f)
    writer.writerows(data)

# Generate FAIR metadata for input and output files
input_metadata = {
    'conformsTo': 'RO-Crate 1.1 (FAIR Digital Object / Research Object)',
    'identifier (PID)': 'https://github.com/jbrownlee/Datasets',
    'license': 'https://creativecommons.org/licenses/by/4.0/',
    'name': 'Task 12 (INPUT) - feature_extraction',
    'description': 'Parse the \'date\' column and add three integer columns \'year\', \'month\', and \'day\' extracted from it. Keep the original columns.',
    'creator': 'German (UPM)',
    'keywords': 'FAIR Digital Objects, Research Object, LLM Benchmark, Code Generation, climatology, feature_extraction',
    'scientific context': 'climatology / feature_extraction',
    'domain metadata': {'operation': 'date_feature_extraction'},
    'file': input_file,
    'encodingFormat': 'text/csv',
    'contentSize': os.path.getsize(input_file),
    'variables': ', '.join(data[0]),
    'shape': f'{len(data)} rows x {len(data[0])} cols',
    'numericColumns': 'temperature',
    'categoricalColumns': 'date',
    'hasMissingValues': 'False'
}

output_metadata = {
    **input_metadata,
    'file': output_file,
    'variables': ', '.join(data[0] + ['year', 'month', 'day']),
    'shape': f'{len(data)} rows x {len(data[0]) + 3} cols',
    'numericColumns': ', '.join(data[0] + ['year', 'month', 'day']),
    'provenance (CreateAction)': f'input={input_file}; output={output_file}; instrument=Python Scientific Data Stack'
}

# Print FAIR metadata
print('=== INPUT FDO (FAIR metadata) ===')
import csv
import os
from urllib.parse import urljoin

# Read the input file
input_file = 'mpg_onehot_input.csv'
data = []
with open(input_file, 'r') as f:
    reader = csv.reader(f)
    next(reader)  # Skip the header line
    data = list(reader)

# Prepare the output data
output_data = [['name'] + ['origin_' + country for country in ['europe', 'japan', 'usa']] + ['mpg'] for _ in data]
for row in data:
    name, origin, mpg = row
    output_data[data.index(row)].append(1 if origin == 'europe' else 0)
    output_data[data.index(row)].append(1 if origin == 'japan' else 0)
    output_data[data.index(row)].append(1 if origin == 'usa' else 0)
    output_data[data.index(row)].append(float(mpg))

# Write the output file
output_file = 'mpg_onehot.csv'
with open(output_file, 'w', newline='') as f:
    writer = csv.writer(f)
    writer.writerows(output_data)

# Generate the FAIR metadata for both input and output files
input_metadata = {
    'conformsTo': 'RO-Crate 1.1 (FAIR Digital Object / Research Object)',
    'identifier': 'https://doi.org/10.24432/C5859H',
    'license': 'https://creativecommons.org/licenses/by/4.0/',
    'name': 'Task 46 (INPUT) - one_hot',
    'description': 'One-hot encode the \'origin\' column into integer 0/1 indicator columns named \'origin_<value>\' (drop the original \'origin\'). Keep the other columns.',
    'creator': 'German (UPM)',
    'keywords': 'FAIR Digital Objects, Research Object, LLM Benchmark, Code Generation, automotive, one_hot',
    'scientific context': 'automotive / one_hot',
    'domain metadata': {'op': 'one_hot'},
    'file': {
        'encodingFormat': 'text/csv',
        'contentSize': os.path.getsize(input_file),
        'variables': 'name, origin, mpg',
        'shape': f'{len(data)} rows x {len(data[0])} cols',
        'numericColumns': 'mpg',
        'categoricalColumns': 'name, origin',
        'hasMissingValues': 'False'
    }
}

output_metadata = {
    'conformsTo': 'RO-Crate 1.1 (FAIR Digital Object / Research Object)',
    'identifier': 'https://doi
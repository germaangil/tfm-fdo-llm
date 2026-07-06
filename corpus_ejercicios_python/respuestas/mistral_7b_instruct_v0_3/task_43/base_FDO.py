import csv
import os
from urllib.parse import urljoin

# Read input file
input_file = 'iowa_input.csv'
output_file = 'iowa_cumulative.csv'

with open(input_file, 'r') as in_file:
    reader = csv.reader(in_file)
    header = next(reader)
    data = [row for row in reader]

# Add cumulative column
data[0].append('cumulative')
for row in data[1:]:
    row.append(sum(int(cell[2]) for cell in data[:row.index()] if cell[2]))

# Write output file
with open(output_file, 'w', newline='') as out_file:
    writer = csv.writer(out_file)
    writer.writerow(header + ['cumulative'])
    writer.writerows(data)

# Generate FDO metadata for input file
input_metadata = {
    'conformsTo': 'RO-Crate 1.1 (FAIR Digital Object / Research Object)',
    'identifier': 'https://github.com/vega/vega-datasets',
    'license': 'https://creativecommons.org/licenses/by/4.0/',
    'name': 'Task 43 (INPUT) - cumulative',
    'description': 'Add a column \'cumulative\' with the cumulative sum of \'net_generation\' (rows are ordered by \'year\').',
    'creator': 'German (UPM)',
    'keywords': 'FAIR Digital Objects, Research Object, LLM Benchmark, Code Generation, energy, cumulative',
    'scientific context': 'energy / cumulative',
    'domain metadata': {'op': 'cumsum'},
    'file': input_file,
    'encodingFormat': 'text/csv',
    'contentSize': os.path.getsize(input_file),
    'variables': ', '.join(header),
    'shape': f'{len(data)} rows x {len(header)} cols',
    'numericColumns': 'net_generation',
    'categoricalColumns': ', '.join(header[:2]),
    'hasMissingValues': 'False'
}

# Generate FDO metadata for output file
output_metadata = input_metadata.copy()
output_metadata['file'] = output_file
output_metadata['variables'] = ', '.join(header + ['cumulative'])
output_metadata['shape'] = f'{len(data)} rows x {len(header) + 1} cols'
output_metadata['numericColumns'] = 'net_generation, cumulative'
output_metadata['provenance'] = {
    'CreateAction': {
        'input': input_file,
        'output': output_file,
        'instrument': 'Python Scientific Data Stack'
    }
}

# Print FDO
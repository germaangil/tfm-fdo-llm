import csv
import math
import os

# Read input file
input_file = 'gapminder_input.csv'
output_file = 'gapminder_logpop.csv'

input_data = {}
with open(input_file, 'r') as f:
    reader = csv.reader(f)
    next(reader)  # Skip header
    shape = (len(list(reader)), len(next(reader)))
    columns = next(reader)
    input_data['data'] = list(reader)
    input_data['shape'] = shape
    input_data['columns'] = columns

# Generate input FDO
input_fdo = {
    'conformsTo': 'RO-Crate 1.1 (FAIR Digital Object / Research Object)',
    'identifier': f'https://www.gapminder.org/data/{os.path.basename(input_file)}',
    'license': 'https://creativecommons.org/licenses/by/4.0/',
    'name': f'Task 45 (INPUT) - log_transform',
    'description': 'Add a column \'log_pop\' equal to the base-10 logarithm (log10) of the \'pop\' column. Keep all original columns.',
    'creator': 'German (UPM)',
    'keywords': 'FAIR Digital Objects, Research Object, LLM Benchmark, Code Generation, economics, log_transform',
    'scientific context': 'economics / log_transform',
    'domain metadata': {'transform': 'log10'},
    'file': {
        'encodingFormat': 'text/csv',
        'contentSize': os.path.getsize(input_file),
        'variables': ', '.join(input_data['columns']),
        'shape': f'{shape[0]} rows x {shape[1]} cols',
        'numericColumns': ', '.join(set(input_data['columns']) - {'country'}),
        'categoricalColumns': 'country',
        'hasMissingValues': 'False'
    }
}

# Apply logarithm transformation
output_data = []
for row in input_data['data']:
    output_data.append(row + [math.log10(float(row[2]))])

# Generate output FDO
output_fdo = {
    'conformsTo': 'RO-Crate 1.1 (FAIR Digital Object / Research Object)',
    'identifier': f'https://www.gapminder.org/data/{os.path.basename(output_file)}',
    'license': 'https://creativecommons.org/licenses/by/4.0/',
    'name': f'Task 45 (OUTPUT) - log_transform',
    'description': 'Add a column \'log_pop\' equal to the base-10 logarithm (log10) of the \'pop\' column. Keep
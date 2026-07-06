import pandas as pd
import os

# Read the input CSV file
input_file = 'seattle_fill_input.csv'
data = pd.read_csv(input_file)

# Fill NaN values using forward fill
data.fillna(method='ffill', inplace=True)

# Write the output CSV file
output_file = 'seattle_filled.csv'
data.to_csv(output_file, index=False)

# Generate FAIR metadata for both input and output files
input_metadata = {
    'conformsTo': 'RO-Crate 1.1 (FAIR Digital Object / Research Object)',
    'identifier (PID)': 'https://github.com/vega/vega-datasets',
    'license': 'https://creativecommons.org/licenses/by/4.0/',
    'name': 'Task 42 (INPUT) - fillna',
    'description': 'The \'temp_max\' column has missing values (NaN). Fill them using forward fill (propagate the last valid observation forward).',
    'creator': 'German (UPM)',
    'keywords': 'FAIR Digital Objects, Research Object, LLM Benchmark, Code Generation, climatology, fillna',
    'scientific context': 'climatology / fillna',
    'domain metadata': {'method': 'ffill'},
    'file': input_file,
    'encodingFormat': 'text/csv',
    'contentSize': os.path.getsize(input_file),
    'variables': 'date, temp_max',
    'shape': str(data.shape),
    'numericColumns': 'temp_max',
    'categoricalColumns': 'date',
    'hasMissingValues': 'True'
}

output_metadata = {
    'conformsTo': 'RO-Crate 1.1 (FAIR Digital Object / Research Object)',
    'identifier (PID)': 'https://github.com/vega/vega-datasets',
    'license': 'https://creativecommons.org/licenses/by/4.0/',
    'name': 'Task 42 (OUTPUT) - fillna',
    'description': 'The \'temp_max\' column has missing values (NaN). Fill them using forward fill (propagate the last valid observation forward).',
    'creator': 'German (UPM)',
    'keywords': 'FAIR Digital Objects, Research Object, LLM Benchmark, Code Generation, climatology, fillna',
    'scientific context': 'climatology / fillna',
    'domain metadata': {'method': 'ffill'},
    'file': output_file,
    'encodingFormat': 'text/csv',
    'contentSize': os.path.getsize(output_file),
    'variables': 'date, temp_max',
    'shape': str(data.shape),
    'numericColumns': 'temp_max',
    'categoricalColumns': 'date',
    'has
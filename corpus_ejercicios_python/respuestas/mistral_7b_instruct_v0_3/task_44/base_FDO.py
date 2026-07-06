import pandas as pd
import os

# Read the input file
input_file = 'titanic_vc_input.csv'
data = pd.read_csv(input_file)

# Perform the transformation
output_data = pd.crosstab(data['class'], normalize=False)
output_data.columns = ['count']
output_data.index = output_data.index.str[0]

# Write the output file
output_file = 'titanic_class_counts.csv'
output_data.to_csv(output_file, index_label='class')

# Generate the FAIR metadata for both input and output files
input_metadata = {
    'conformsTo': 'RO-Crate 1.1 (FAIR Digital Object / Research Object)',
    'identifier (PID)': 'https://www.encyclopedia-titanica.org/',
    'license': 'https://creativecommons.org/licenses/by/4.0/',
    'name': 'Task 44 (INPUT) - value_counts',
    'description': 'Count how many rows fall in each distinct value of the \'class\' column. Output columns: class, count.',
    'creator': 'German (UPM)',
    'keywords': 'FAIR Digital Objects, Research Object, LLM Benchmark, Code Generation, demographics, value_counts',
    'scientific context': 'demographics / value_counts',
    'domain metadata': {'op': 'value_counts'},
    'file': {
        input_file: {
            'encodingFormat': 'text/csv',
            'contentSize': os.path.getsize(input_file),
            'variables': 'class',
            'shape': str(data.shape),
            'categoricalColumns': 'class',
            'hasMissingValues': 'False'
        }
    }
}

output_metadata = {
    'conformsTo': 'RO-Crate 1.1 (FAIR Digital Object / Research Object)',
    'identifier (PID)': 'https://www.encyclopedia-titanica.org/',
    'license': 'https://creativecommons.org/licenses/by/4.0/',
    'name': 'Task 44 (OUTPUT) - value_counts',
    'description': 'Count how many rows fall in each distinct value of the \'class\' column. Output columns: class, count.',
    'creator': 'German (UPM)',
    'keywords': 'FAIR Digital Objects, Research Object, LLM Benchmark, Code Generation, demographics, value_counts',
    'scientific context': 'demographics / value_counts',
    'domain metadata': {'op': 'value_counts'},
    'file': {
        output_file: {
            'encodingFormat': 'text/csv',
            'contentSize': os.path.getsize(output
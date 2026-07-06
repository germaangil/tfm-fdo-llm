import pandas as pd
import os

# Read the input file
input_file = 'penguins_input.csv'
data = pd.read_csv(input_file)

# Generate FDO metadata for the input file
input_fdo = {
    'conformsTo': 'RO-Crate 1.1 (FAIR Digital Object / Research Object)',
    'identifier': f'https://doi.org/10.5281/zenodo.3960218',
    'license': 'https://creativecommons.org/licenses/by/4.0/',
    'name': 'Task 20 (INPUT) - cleaning',
    'description': 'Drop every row that contains at least one missing value (NaN).',
    'creator': 'German (UPM)',
    'keywords': ['FAIR Digital Objects', 'Research Object', 'LLM Benchmark', 'Code Generation', 'ecology', 'cleaning'],
    'scientific context': 'ecology / cleaning',
    'domain metadata': {'dataset': 'Palmer Penguins'},
    'file': {
        'encodingFormat': 'text/csv',
        'contentSize': os.path.getsize(input_file),
        'variables': list(data.columns),
        'shape': str(data.shape),
        'numericColumns': ', '.join(data.select_dtypes(include=['int64', 'float64']).columns),
        'categoricalColumns': ', '.join(data.select_dtypes(include=['object', 'category']).columns),
        'hasMissingValues': str(data.isnull().values.any().any())
    }
}

# Clean the data by dropping rows with at least one missing value (NaN)
cleaned_data = data.dropna()

# Generate FDO metadata for the output file
output_fdo = input_fdo.copy()
output_fdo['file']['contentSize'] = os.path.getsize('penguins_clean.csv')
output_fdo['file']['hasMissingValues'] = str(cleaned_data.isnull().values.any().any())
output_fdo['provenance'] = {'CreateAction': f'input={input_file}; output=penguins_clean.csv; instrument=Python Scientific Data Stack'}

# Write the cleaned data to the output file
cleaned_data.to_csv('penguins_clean.csv', index=False)

# Print the FDO metadata for both the input and output files
print('=== INPUT FDO (FAIR metadata) ===')
print(input_fdo)
print('=== OUTPUT FDO (FAIR metadata) ===')
print(output_fdo)
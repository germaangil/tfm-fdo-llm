import pandas as pd
from io import StringIO

# Read input data
input_data = pd.read_csv('bcancer_input.csv', header=None)

# Compute statistics
stats = input_data.describe(percentiles=[0, 0.25, 0.5, 0.75, 1], ddof=1)
stats = stats[['mean', 'std', 'min', '25%', '50%', '75%', 'max']]
stats.columns = ['mean', 'std', 'min', 'q1', 'median', 'q3', 'max']
stats = stats[['mean radius', 'mean texture', 'mean area']]

# Write output data
output_data = stats.rename(columns={'mean radius': 'column', 'mean texture': 'texture', 'mean area': 'area'})
output_data = output_data[['column', 'mean', 'std', 'min', 'max']]

# Create FAIR metadata for output data
output_fdo = {
    'conformsTo': 'RO-Crate 1.1 (FAIR Digital Object / Research Object)',
    'identifier': 'https://doi.org/10.24432/C5DW2B',
    'license': 'https://creativecommons.org/licenses/by/4.0/',
    'name': 'Task 24 (OUTPUT) - descriptive_stats',
    'description': 'For each column compute its mean, standard deviation (sample, ddof=1), minimum and maximum. Output one row per input column with columns: column, mean, std, min, max.',
    'creator': 'German (UPM)',
    'keywords': ['FAIR Digital Objects', 'Research Object', 'LLM Benchmark', 'Code Generation', 'health', 'descriptive_stats'],
    'scientific context': 'health / descriptive_stats',
    'domain metadata': {'dataset': 'Breast Cancer Wisconsin (UCI)'},
    'file': 'bcancer_stats.csv',
    'encodingFormat': 'text/csv',
    'contentSize': str(len(output_data)),
    'variables': ', '.join(output_data.columns),
    'shape': str(output_data.shape),
    'numericColumns': ', '.join(output_data.select_dtypes(include=['float64']).columns),
    'categoricalColumns': ', '.join(output_data.select_dtypes(include=['object']).columns),
    'hasMissingValues': 'False',
    'provenance': {'CreateAction': f'input=bcancer_input.csv; output=bcancer_stats.csv; instrument=Python Scientific Data Stack'}
}

# Write output data to file
output_data.to_csv('bcancer_stats.csv', index=False)
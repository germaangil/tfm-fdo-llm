import pandas as pd
from io import StringIO

# Read the input file
input_df = pd.read_csv('mpg_bin_input.csv', header=None)
input_df.columns = ['name', 'horsepower']

# Define the bins and labels for horsepower
bins = [0, 75, 150, 300]
labels = ['low', 'medium', 'high']

# Add the new column 'hp_category' based on the binned horsepower
input_df['hp_category'] = pd.cut(input_df['horsepower'], bins=bins, labels=labels, right=True)

# Write the output dataframe to a CSV file
output_df = input_df[['name', 'horsepower', 'hp_category']]
output_df.to_csv('mpg_hp_bins.csv', index=False)

# Generate FAIR metadata for the input file
input_metadata = {
    'conformsTo': 'RO-Crate 1.1 (FAIR Digital Object / Research Object)',
    'identifier': 'https://doi.org/10.24432/C5859H',
    'license': 'https://creativecommons.org/licenses/by/4.0/',
    'name': 'Task 34 (INPUT) - binning',
    'description': 'Add a column \'hp_category\' by binning \'horsepower\' with the edges [0, 75, 150, 300] and labels [\'low\', \'medium\', \'high\'] (right-inclusive intervals, as pandas.cut default).',
    'creator': 'German (UPM)',
    'keywords': 'FAIR Digital Objects, Research Object, LLM Benchmark, Code Generation, automotive, binning',
    'scientific context': 'automotive / binning',
    'domain metadata': {'bins': bins},
    'file': 'mpg_bin_input.csv',
    'encodingFormat': 'text/csv',
    'contentSize': len(open('mpg_bin_input.csv', 'rb').read()),
    'variables': 'name, horsepower',
    'shape': str(input_df.shape),
    'numericColumns': 'horsepower',
    'categoricalColumns': 'name',
    'hasMissingValues': 'False'
}

# Generate FAIR metadata for the output file
output_metadata = {
    'conformsTo': 'RO-Crate 1.1 (FAIR Digital Object / Research Object)',
    'identifier': 'https://doi.org/10.24432/C5859H',
    'license': 'https://creativecommons.org/licenses/by/4.0/',
    'name': 'Task 34 (OUTPUT) - binning',
    'description': 'Add a column
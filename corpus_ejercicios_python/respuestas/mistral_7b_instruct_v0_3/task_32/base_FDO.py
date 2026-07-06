import pandas as pd
import numpy as np
from io import StringIO

# Read the input file
input_df = pd.read_csv(open('tips_pivot_input.csv', 'r'), header=None)

# Pivot the data
pivot_df = input_df.pivot(index='day', columns='time', values='tip').reset_index()

# Calculate the mean for each group
pivot_df['Dinner'] = pivot_df[['Dinner', 'Lunch']].mean(axis=1)
pivot_df['Lunch'] = pivot_df[['Dinner', 'Lunch']].mean(axis=1)
pivot_df = pivot_df[['day', 'Dinner', 'Lunch']]

# Write the output file
output_df = pivot_df.groupby('day').first().reset_index()
output_df.to_csv('tips_pivot.csv', index=False, header=False)

# Generate FAIR metadata for the input file
input_metadata = {
    'conformsTo': 'RO-Crate 1.1 (FAIR Digital Object / Research Object)',
    'identifier (PID)': 'https://doi.org/10.1201/b19708',
    'license': 'https://creativecommons.org/licenses/by/4.0/',
    'name': 'Task 32 (INPUT) - pivot_table',
    'description': 'Build a pivot table with the mean of \'tip\', using \'day\' as rows and \'time\' as columns. Reset the index so \'day\' is a column.',
    'creator': 'German (UPM)',
    'keywords': 'FAIR Digital Objects, Research Object, LLM Benchmark, Code Generation, hospitality, pivot_table',
    'scientific context': 'hospitality / pivot_table',
    'domain metadata': {'agg': 'mean'},
    'file': 'tips_pivot_input.csv',
    'encodingFormat': 'text/csv',
    'contentSize': len(open('tips_pivot_input.csv', 'r').read()),
    'variables': input_df.columns.tolist(),
    'shape': str(input_df.shape),
    'numericColumns': input_df.select_dtypes(include=[np.number]).columns.tolist(),
    'categoricalColumns': input_df.select_dtypes(include=[object]).columns.tolist(),
    'hasMissingValues': False
}

# Generate FAIR metadata for the output file
output_metadata = {
    'conformsTo': 'RO-Crate 1.1 (FAIR Digital Object / Research Object)',
    'identifier (PID)': 'https://doi.org/10.1201/b19708',
    'license': 'https://creativecommons.org/licenses/by/4.0/',
    'name': 'Task 32 (
import pandas as pd
import numpy as np
from io import StringIO

# Read input CSV file
input_df = pd.read_csv('temp_rolling_input.csv', header=None, names=['date', 'temperature'])

# Calculate rolling mean of 'temperature' column with a window size of 7
window_size = 7
rolling_mean = input_df['temperature'].rolling(window_size, min_periods=1, closed='left').mean()

# Concatenate original dataframe and rolling mean series
output_df = pd.concat([input_df, rolling_mean.reset_index(drop=True, inplace=False)], axis=1)
output_df.columns = ['date', 'temperature', 'rolling_mean_7']

# Write output CSV file
output_df.to_csv('temp_rolling_output.csv', index=False)

# Generate FAIR metadata for input and output files
input_metadata = {
    'conformsTo': 'RO-Crate 1.1 (FAIR Digital Object / Research Object)',
    'identifier (PID)': 'https://github.com/jbrownlee/Datasets',
    'license': 'https://creativecommons.org/licenses/by/4.0/',
    'name': 'Task 14 (INPUT) - rolling_window',
    'description': 'Add a column \'rolling_mean_7\' with the 7-period simple moving average of the \'temperature\' column (leading values are NaN).',
    'creator': 'German (UPM)',
    'keywords': 'FAIR Digital Objects, Research Object, LLM Benchmark, Code Generation, climatology, rolling_window',
    'scientific context': 'climatology / rolling_window',
    'domain metadata': {'window': 7},
    'file': 'temp_rolling_input.csv',
    'encodingFormat': 'text/csv',
    'contentSize': len(input_df.to_csv()),
    'variables': ', '.join(input_df.columns),
    'shape': str(input_df.shape),
    'numericColumns': 'temperature',
    'categoricalColumns': 'date',
    'hasMissingValues': 'False'
}

output_metadata = {
    'conformsTo': 'RO-Crate 1.1 (FAIR Digital Object / Research Object)',
    'identifier (PID)': 'https://github.com/jbrownlee/Datasets',
    'license': 'https://creativecommons.org/licenses/by/4.0/',
    'name': 'Task 14 (OUTPUT) - rolling_window',
    'description': 'Add a column \'rolling_mean_7\' with the 7-period simple moving average of the \'temperature\' column (leading values are NaN).',
    'creator': 'German (UPM)',
    'keywords': 'FAIR Digital Objects,
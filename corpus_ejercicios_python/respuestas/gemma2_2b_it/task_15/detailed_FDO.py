import pandas as pd
import numpy as np

# Read input data
df_input = pd.read_csv('temp_minmax_input.csv')

# Group by month and calculate min/max
df_output = df_input.groupby(['date']).agg({'temperature': ['min', 'max']})

# Rename columns
df_output.columns = ['date', 'min', 'max']

# Write output to file
df_output.to_csv('temp_minmax_output.csv', index=False)
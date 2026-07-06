import pandas as pd
import numpy as np

# Read input data
df = pd.read_csv('temp_minmax_input.csv')

# Calculate minimum and maximum temperatures
df['min'] = df['temperature'].min()
df['max'] = df['temperature'].max()

# Write output data
df.to_csv('temp_minmax_output.csv', index=False)
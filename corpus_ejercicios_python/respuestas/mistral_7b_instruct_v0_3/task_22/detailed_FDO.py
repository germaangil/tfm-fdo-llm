import pandas as pd

# Read input data
input_data = pd.read_csv('airpassengers_input.csv')

# Pivot the dataframe
output_data = input_data.pivot(index='year', columns='month', values='passengers')

# Write output data
output_data.to_csv('airpassengers_wide.csv', index=False)
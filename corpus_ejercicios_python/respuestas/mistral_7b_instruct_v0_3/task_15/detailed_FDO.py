import pandas as pd

# Read input data
input_data = pd.read_csv('temp_minmax_input.csv')

# Group data by month and compute min and max temperature per month
grouped = input_data.groupby(input_data['date'].str.slice(0, 7)).agg(['min', 'max'])

# Rename columns to match expected output format
grouped.columns = ['date', 'min', 'max']

# Write output data
grouped.to_csv('temp_minmax_output.csv', index=False)
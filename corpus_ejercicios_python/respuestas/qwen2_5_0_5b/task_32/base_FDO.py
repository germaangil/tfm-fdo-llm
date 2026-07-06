import pandas as pd

# Read the input data from the CSV file
input_data = pd.read_csv('tips_pivot_input.csv')

# Pivot the data to get the desired output
pivot_output = input_data.pivot(index='day', columns='time', values='tip').reset_index()

# Write the pivoted data to the CSV file
pivot_output.to_csv('tips_pivot.csv', index=False)
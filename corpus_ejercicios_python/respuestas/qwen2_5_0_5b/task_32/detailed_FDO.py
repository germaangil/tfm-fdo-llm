import pandas as pd

# Load the input data
input_data = pd.read_csv('tips_pivot_input.csv')

# Pivot the data to get the desired output
output_data = input_data.pivot_table(index='day', columns='time', values='tip', aggfunc='mean').reset_index()

# Save the output data to a new CSV file
output_data.to_csv('tips_pivot_output.csv', index=False)
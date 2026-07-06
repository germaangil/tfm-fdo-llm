import pandas as pd

# Read input data
input_data = pd.read_csv('titanic_ct_input.csv', header=None)

# Perform transformation: pivot table
output_data = input_data.pivot_table(values='0', index='1', columns='2', aggfunc='size')

# Reset index to preserve column order
output_data.reset_index(inplace=True)

# Write output data
output_data.to_csv('titanic_crosstab.csv', index=False)
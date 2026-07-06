import pandas as pd

# Read the input data from the first CSV file
input_data = pd.read_csv('titanic_ct_input.csv')

# Write the transformed data to the output CSV file
output_data = input_data.pivot_table(index='survived', columns='class', values='class', aggfunc='first').reset_index()
output_data.to_csv('titanic_crosstab.csv', index=False)
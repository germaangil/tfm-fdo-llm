import pandas as pd

# Read the input data from the CSV file
input_data = pd.read_csv('mpg_agg_input.csv')

# Write the transformed data to the CSV file with the specified transformation
output_data = input_data.groupby(['origin'])['mpg'].mean().reset_index()
output_data.columns = ['origin', 'mpg']

# Save the output data back to the CSV file
output_data.to_csv('mpg_by_origin.csv', index=False)
import pandas as pd

# Read the input data from the first CSV file
input_data = pd.read_csv('mpg_agg_input.csv')

# Write the transformed data to the second CSV file
output_data = input_data[['origin', 'mpg']].rename(columns={'mpg': 'mpg'}).to_csv('mpg_by_origin.csv', index=False)

print(output_data)
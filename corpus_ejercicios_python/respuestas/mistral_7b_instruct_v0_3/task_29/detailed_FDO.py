import pandas as pd

# Read input data
input_data = pd.read_csv('planets_rank_input.csv')

# Sort the dataframe by 'orbital_period' in descending order and select the top 10 rows
output_data = input_data.sort_values('orbital_period', ascending=False).head(10)

# Write the output data to the expected output file
output_data.to_csv('planets_top10.csv', index=False)
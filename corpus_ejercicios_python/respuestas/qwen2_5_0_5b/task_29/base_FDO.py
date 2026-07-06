import pandas as pd

# Read the input data from the CSV file
input_data = pd.read_csv('planets_rank_input.csv')

# Transform the data to match the expected output format
output_data = input_data.sort_values(by='orbital_period', ascending=False).head(10)

# Write the transformed data back to the CSV file
output_data.to_csv('planets_top10.csv', index=False)
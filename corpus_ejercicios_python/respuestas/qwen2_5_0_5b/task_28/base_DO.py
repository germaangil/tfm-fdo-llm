import pandas as pd

# Read the input data from the first CSV file
input_data = pd.read_csv('planets_filter_input.csv')

# Write the transformed data to the output CSV file
output_data = input_data[['method', 'number', 'orbital_period', 'mass', 'distance', 'year']].to_csv('planets_transit.csv', index=False)

print(output_data)
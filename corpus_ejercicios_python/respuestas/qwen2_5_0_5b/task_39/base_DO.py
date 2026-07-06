import pandas as pd

# Read the input CSV file
input_data = pd.read_csv('co2_input.csv')

# Write the transformed data to an output CSV file
output_data = input_data.rename(columns={'date': 'year', 'co2': 'co2'})
output_data.to_csv('co2_annual.csv', index=False)
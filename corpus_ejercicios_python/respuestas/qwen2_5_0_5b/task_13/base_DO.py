import pandas as pd

# Read the input data from the CSV file
input_data = pd.read_csv('temp_celsius_k_input.csv')

# Write the transformed data to the output CSV file
output_data = input_data.rename(columns={'date': 'date', 'temperature': 'temperature_k'})
output_data.to_csv('temp_kelvin_output.csv', index=False)
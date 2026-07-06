import pandas as pd

# Read the input data
input_data = pd.read_csv('temp_celsius_k_input.csv')

# Transform the 'temperature' column to Kelvin
output_data = input_data.assign(temperature_k=input_data['temperature'] + 273.15)

# Write the transformed data back to a CSV file
output_data.to_csv('temp_kelvin_output.csv', index=False)
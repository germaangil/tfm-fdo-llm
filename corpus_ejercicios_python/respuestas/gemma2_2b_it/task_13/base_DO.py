import pandas as pd

# Read input data
input_data = pd.read_csv("temp_celsius_k_input.csv")

# Convert temperature from Celsius to Kelvin
input_data['temperature_k'] = input_data['temperature'] * 9 / 5 + 32

# Write output data
output_data = input_data.rename(columns={'temperature': 'temperature_k'})
output_data.to_csv("temp_kelvin_output.csv", index=False)
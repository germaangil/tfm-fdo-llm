import pandas as pd

# Read input data
input_data = pd.read_csv('temp_celsius_raw.csv', header=None, names=['date', 'temperature'])

# Convert temperature from Celsius to Fahrenheit
input_data['temperature_f'] = (input_data['temperature'] * 9 / 5) + 32

# Write output data
output_data = input_data[['date', 'temperature_f']]
output_data.to_csv('temp_fahrenheit_real.csv', index=False)
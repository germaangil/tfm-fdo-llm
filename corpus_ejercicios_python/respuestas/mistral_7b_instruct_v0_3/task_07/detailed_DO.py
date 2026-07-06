import pandas as pd

# Read the input CSV file
input_df = pd.read_csv('temp_celsius_raw.csv', header=None, parse_dates=['date'], index_col='date')
input_df.columns = ['date', 'temperature']

# Convert temperature from Celsius to Fahrenheit
output_df = input_df.copy()
output_df['temperature_f'] = output_df['temperature'] * 9 / 5 + 32

# Write the output CSV file
output_df.to_csv('temp_fahrenheit_real.csv', index_label='date', header=True)
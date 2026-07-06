import pandas as pd

# Read the input CSV file
input_df = pd.read_csv('temp_celsius_k_input.csv')

# Convert Celsius to Kelvin
input_df['temperature_k'] = input_df['temperature'] + 273.15

# Set the new column as the main column
input_df = input_df[['date', 'temperature_k']]

# Set the new column name as the main column
input_df.columns = ['date', 'temperature']

# Write the output CSV file
output_df = input_df.rename(columns={'temperature': 'temperature_k'})
output_df.to_csv('temp_kelvin_output.csv', index=False)
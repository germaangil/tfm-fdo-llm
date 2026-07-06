import pandas as pd

# Read the input data
input_data = pd.read_csv('temp_dates_input.csv')

# Transform the input data to create the output data
output_data = input_data[['date', 'temperature', 'year', 'month', 'day']].copy()

# Rename columns for clarity
output_data.columns = ['date', 'temperature', 'year', 'month', 'day']

# Write the transformed data back to a new CSV file
output_data.to_csv('temp_dates_features.csv', index=False)
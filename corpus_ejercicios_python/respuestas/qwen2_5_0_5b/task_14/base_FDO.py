import pandas as pd

# Read the input data from the CSV file
input_data = pd.read_csv('temp_rolling_input.csv')

# Perform the rolling window operation on the 'temperature' column
output_data = input_data['temperature'].rolling(window=7).mean()

# Write the output data to the new CSV file
output_data.to_csv('temp_rolling_output.csv', index=False)
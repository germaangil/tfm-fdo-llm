import pandas as pd

# Read input data
input_data = pd.read_csv('temp_rolling_input.csv')

# Define rolling window
window = 7

# Calculate rolling mean
input_data['rolling_mean_7'] = input_data['temperature'].rolling(window=window, min_periods=1, closed='left').mean()

# Write output data
output_data = input_data.copy()
output_data.to_csv('temp_rolling_output.csv', index=False)
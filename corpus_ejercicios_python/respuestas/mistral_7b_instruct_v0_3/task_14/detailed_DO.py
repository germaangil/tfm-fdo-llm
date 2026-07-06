import pandas as pd

# Read the input CSV file
input_df = pd.read_csv('temp_rolling_input.csv', parse_dates=['date'], index_col='date')

# Calculate the rolling mean of 'temperature' over a window of 7 days
input_df['rolling_mean_7'] = input_df['temperature'].rolling(window=7, min_periods=1, closed='left').mean()

# Write the output CSV file
output_df = input_df[['date', 'temperature', 'rolling_mean_7']]
output_df.to_csv('temp_rolling_output.csv', index_label='date')
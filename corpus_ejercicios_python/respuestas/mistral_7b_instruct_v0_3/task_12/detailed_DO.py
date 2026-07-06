import pandas as pd

# Read the input CSV file
input_df = pd.read_csv('temp_dates_input.csv', header=None, parse_dates=['date'], infer_datetime_format=True)

# Extract year, month, and day from the date column
input_df['year'] = input_df['date'].dt.year
input_df['month'] = input_df['date'].dt.month
input_df['day'] = input_df['date'].dt.day

# Rename the columns
input_df.rename(columns={0: 'date', 1: 'temperature'}, inplace=True)

# Write the output CSV file
output_df = input_df[['date', 'temperature', 'year', 'month', 'day']]
output_df.to_csv('temp_dates_features.csv', index=False)
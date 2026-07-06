import pandas as pd

# Read the input CSV file
input_df = pd.read_csv('noaa_missing_telemetry.csv', parse_dates=['date'], index_col='date')

# Interpolate the missing values
interpolated_df = input_df.interpolate(method='linear', limit_direction='both')

# Write the output CSV file
interpolated_df.to_csv('noaa_interpolated_telemetry.csv', index_label='date')
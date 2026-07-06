import pandas as pd

# Read the input CSV file
input_df = pd.read_csv('temp_minmax_input.csv', parse_dates=['date'], index_col='date')

# Calculate the minimum and maximum temperatures for each month
months = input_df.index.year.map(str) + input_df.index.month.map(str).strpad(2, fillchar='0')
monthly_min = input_df.groupby(months).min('temperature')
monthly_max = input_df.groupby(months).max('temperature')

# Merge the monthly min and max dataframes
output_df = pd.concat([monthly_min, monthly_max], axis=1)
output_df.columns = ['min', 'max']
output_df.reset_index(inplace=True)
output_df.columns = ['date', 'min', 'max']

# Write the output CSV file
output_df.to_csv('temp_minmax_output.csv', index=False)
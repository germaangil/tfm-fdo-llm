import pandas as pd

# Read the input CSV file
input_df = pd.read_csv('co2_input.csv', parse_dates=['date'], index_col='date')

# Calculate the annual average CO2 level
input_df['year'] = input_df.index.year
annual_df = input_df.groupby('year').mean()

# Write the output CSV file
annual_df.to_csv('co2_annual.csv', index=False)
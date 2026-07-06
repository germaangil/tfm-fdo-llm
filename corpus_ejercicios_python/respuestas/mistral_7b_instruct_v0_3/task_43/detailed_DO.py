import pandas as pd

# Read the input CSV file
input_df = pd.read_csv('iowa_input.csv', parse_dates=['year'])

# Calculate the cumulative sum for 'net_generation' column
output_df = input_df.set_index('year').groupby('source')['net_generation'].cumsum().reset_index()

# Add the 'net_generation' column to the output DataFrame
output_df[['year', 'source', 'net_generation']] = input_df[['year', 'source', 'net_generation']]

# Write the output CSV file
output_df.to_csv('iowa_cumulative.csv', index=False)
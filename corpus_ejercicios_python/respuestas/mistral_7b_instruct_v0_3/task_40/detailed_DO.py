import pandas as pd

# Read the input CSV file
input_df = pd.read_csv('sunspots_input.csv', header=None, names=['YEAR', 'SUNACTIVITY'])

# Calculate the difference between the current and previous SUNACTIVITY values
input_df['diff'] = input_df['SUNACTIVITY'].diff()

# Fill NaN values with 0 (for the first row)
input_df.loc[0, 'diff'] = 0

# Write the output CSV file
output_df = input_df[['YEAR', 'SUNACTIVITY', 'diff']]
output_df.to_csv('sunspots_diff.csv', index=False)
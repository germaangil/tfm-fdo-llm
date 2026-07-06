import pandas as pd

# Read the input CSV file
input_df = pd.read_csv('mpg_agg_input.csv', header=None)

# Perform the transformation: Calculate the average MPG for each origin
input_df.rename(columns={0: 'mpg', 1: 'origin', 2: 'name'}, inplace=True)
grouped = input_df.groupby('origin').mean()
grouped.reset_index(inplace=True)

# Write the output CSV file
output_df = grouped[['origin', 'mpg']]
output_df.to_csv('mpg_by_origin.csv', index=False)
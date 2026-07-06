import pandas as pd

# Read the input CSV file
input_df = pd.read_csv('tips_pivot_input.csv')

# Pivot the dataframe
output_df = input_df.pivot(index=['day', 'time', 'size'], columns='meal', values='tip').reset_index(level=0, drop=True)

# Write the output CSV file
output_df.to_csv('tips_pivot.csv', index=False)
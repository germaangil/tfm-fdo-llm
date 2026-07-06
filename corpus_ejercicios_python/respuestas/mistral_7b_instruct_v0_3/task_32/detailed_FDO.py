import pandas as pd

# Read the input file
input_df = pd.read_csv('tips_pivot_input.csv')

# Perform the pivot operation
output_df = input_df.pivot(index='day', columns='time', values='tip').reset_index()

# Write the output file
output_df.to_csv('tips_pivot.csv', index=False)
import pandas as pd

# Read the input CSV file
input_df = pd.read_csv('bcancer_input.csv')

# Write the transformed data to the output CSV file
output_df = input_df.copy()
output_df.to_csv('bcancer_stats.csv', index=False)
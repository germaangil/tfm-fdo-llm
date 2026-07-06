import pandas as pd

# Read the input file
input_df = pd.read_csv('penguins_input.csv')

# Drop rows with at least one missing value
output_df = input_df.dropna()

# Write the output file
output_df.to_csv('penguins_clean.csv', index=False)
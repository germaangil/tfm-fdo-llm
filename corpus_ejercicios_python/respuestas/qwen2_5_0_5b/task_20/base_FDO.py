import pandas as pd

# Read the input CSV file
input_df = pd.read_csv('penguins_input.csv')

# Write the cleaned DataFrame to a new CSV file
output_df = input_df.dropna(how='any').reset_index(drop=True)

# Save the output DataFrame to a new CSV file
output_df.to_csv('penguins_clean.csv', index=False)
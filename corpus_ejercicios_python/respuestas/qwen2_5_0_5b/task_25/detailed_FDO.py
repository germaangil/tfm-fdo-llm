import pandas as pd

# Load the input CSV file
wine_df = pd.read_csv('wine_input.csv')

# Create the output DataFrame with the same structure but with additional columns
output_df = wine_df.copy()
output_df['feature'] = range(1, len(output_df.columns) + 1)

# Rename columns to match the expected output format
output_df.rename(columns={'feature': 'feature'}, inplace=True)

# Save the output DataFrame to a new CSV file
output_df.to_csv('wine_corr.csv', index=False)
import pandas as pd

# Read the input CSV file
input_df = pd.read_csv('mpg_clean_input.csv')

# Write the cleaned DataFrame to a new CSV file
output_df = input_df.dropna(how='any').astype({'horsepower': int}).rename(columns={'name': 'name', 'horsepower': 'horsepower', 'mpg': 'mpg'})
output_df.to_csv('mpg_clean_output.csv', index=False)
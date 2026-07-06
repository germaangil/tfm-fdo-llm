import pandas as pd

# Load the input data into a DataFrame
input_df = pd.read_csv('bcancer_input.csv')

# Create a new DataFrame with the same structure but without the original header row
output_df = input_df.drop(columns=input_df.columns[0])

# Rename the columns to match the expected output format
output_df.columns = ['column', 'mean', 'std', 'min', 'max']

# Save the output DataFrame to a CSV file
output_df.to_csv('bcancer_stats.csv', index=False)
import pandas as pd

# Read the input CSV file
input_df = pd.read_csv('iowa_input.csv')

# Transform the data to create the output DataFrame
output_df = input_df.copy()
output_df['cumulative'] = output_df['net_generation'].cumsum()

# Write the transformed DataFrame back to a new CSV file
output_df.to_csv('iowa_cumulative.csv', index=False)
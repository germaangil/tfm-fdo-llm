import pandas as pd

# Load the input CSV file into a DataFrame
input_df = pd.read_csv('co2_input.csv')

# Create a new DataFrame with the same structure but with the year as the index
output_df = input_df.set_index('year').reset_index()

# Save the output DataFrame to a new CSV file
output_df.to_csv('co2_annual.csv', index=False)
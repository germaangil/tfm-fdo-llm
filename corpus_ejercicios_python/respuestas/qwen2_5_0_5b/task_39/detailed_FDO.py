import pandas as pd

# Load the input CSV file
input_file = 'co2_input.csv'
df_input = pd.read_csv(input_file)

# Create the output CSV file with the same structure
output_file = 'co2_annual.csv'
df_output = df_input.copy()

# Rename columns if necessary
df_output.columns = ['year', 'co2']

# Save the output DataFrame to a new CSV file
df_output.to_csv(output_file, index=False)
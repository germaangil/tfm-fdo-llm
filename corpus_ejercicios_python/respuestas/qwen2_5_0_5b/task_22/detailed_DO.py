import pandas as pd

# Input data file path
input_file = "airpassengers_input.csv"

# Output data file path
output_file = "airpassengers_wide.csv"

# Read the input CSV file into a DataFrame
df_input = pd.read_csv(input_file)

# Create a wide format DataFrame to match the expected output
df_output = df_input.pivot(index='year', columns='month', values='passengers')

# Save the resulting wide format DataFrame to the output CSV file
df_output.to_csv(output_file, index=False)
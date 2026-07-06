import pandas as pd

# Input file path
input_file = "seattle_fill_input.csv"

# Output file path
output_file = "seattle_filled.csv"

# Read the input file into a DataFrame
df_input = pd.read_csv(input_file)

# Create a new DataFrame with the same structure but filled with zeros
df_output = df_input.fillna(0).astype(float)

# Save the output to a CSV file
df_output.to_csv(output_file, index=False)
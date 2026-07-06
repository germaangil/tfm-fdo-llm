import pandas as pd

input_file = "planets_clean_input.csv"
output_file = "planets_clean.csv"

# Read the input file
df = pd.read_csv(input_file)

# Drop rows with missing 'mass' values
df = df.dropna(subset=['mass'])

# Write the output file
df.to_csv(output_file, index=False)
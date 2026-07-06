import pandas as pd

# Read the input file
input_file = 'planets_clean_input.csv'
df_input = pd.read_csv(input_file)

# Write the output file
output_file = 'planets_clean.csv'
df_output = df_input.copy()

# Drop rows with missing 'mass' values
df_output = df_output.dropna(subset=['mass'])

# Save the output file
df_output.to_csv(output_file, index=False)
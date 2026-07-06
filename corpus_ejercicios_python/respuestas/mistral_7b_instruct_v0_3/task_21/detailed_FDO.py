import pandas as pd

# Read the input file
input_df = pd.read_csv('penguins_mass_input.csv')

# Perform the transformation
output_df = input_df.copy()
output_df['body_mass_kg'] = output_df['body_mass_g'] / 1000

# Write the output file
output_df.to_csv('penguins_mass_kg.csv', index=False)
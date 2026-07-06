import pandas as pd

# Read the input CSV file
input_df = pd.read_csv('penguins_mass_input.csv')

# Write the transformed DataFrame to the output CSV file
output_df = input_df.copy()
output_df['body_mass_kg'] = output_df['body_mass_g'] / 1000

# Save the output DataFrame back to a new CSV file
output_df.to_csv('penguins_mass_kg.csv', index=False)
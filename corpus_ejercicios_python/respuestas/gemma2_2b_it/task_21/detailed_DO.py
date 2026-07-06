import pandas as pd

# Read the input CSV file
input_df = pd.read_csv("penguins_mass_input.csv")

# Convert the 'body_mass_g' column to 'body_mass_kg'
input_df["body_mass_kg"] = input_df["body_mass_g"] * 0.001

# Save the output CSV file
output_df = input_df.copy()
output_df.to_csv("penguins_mass_kg.csv", index=False)
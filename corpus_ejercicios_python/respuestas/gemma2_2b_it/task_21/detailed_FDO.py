import pandas as pd
import numpy as np

# Read input data
input_df = pd.read_csv("penguins_mass_input.csv")

# Convert body_mass_g to body_mass_kg
input_df["body_mass_kg"] = input_df["body_mass_g"] / 1000

# Write output data
output_df = input_df.copy()
output_df.to_csv("penguins_mass_kg.csv", index=False)
import pandas as pd
import numpy as np

# Read the input data
df = pd.read_csv("planets_clean_input.csv")

# Filter out rows with missing 'mass' values
df = df[df['mass'].notna()]

# Save the cleaned data to a new CSV file
df.to_csv("planets_clean.csv", index=False)
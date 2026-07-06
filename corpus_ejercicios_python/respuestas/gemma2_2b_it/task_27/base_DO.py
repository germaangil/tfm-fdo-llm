import pandas as pd

# Read the input file
df = pd.read_csv("planets_clean_input.csv")

# Write the output file
df.to_csv("planets_clean.csv", index=False)
import pandas as pd

# Read the input CSV file
df = pd.read_csv("wine_input.csv")

# Rename the columns
df.columns = ["feature", "alcohol", "malic_acid", "ash", "magnesium"]

# Create the output CSV file
df.to_csv("wine_corr.csv", index=False)
import pandas as pd

# Read the input CSV file
df = pd.read_csv("seattle_fill_input.csv")

# Fill the missing values with forward fill
df["temp_max"] = df["temp_max"].ffill()

# Write the output CSV file
df.to_csv("seattle_filled.csv", index=False)
import pandas as pd

# Read the input CSV file
df = pd.read_csv("mpg_bin_input.csv")

# Create the output CSV file
df.to_csv("mpg_hp_bins.csv", index=False)
import pandas as pd

# Read the input CSV file
df = pd.read_csv("mpg_clean_input.csv")

# Rename columns to match the expected output
df.columns = ["name", "horsepower", "mpg"]

# Save the transformed data to the output CSV file
df.to_csv("mpg_clean.csv", index=False)
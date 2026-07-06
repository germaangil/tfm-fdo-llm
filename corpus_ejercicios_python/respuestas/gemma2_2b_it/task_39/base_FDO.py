import pandas as pd

# Read the input CSV file
df = pd.read_csv("co2_input.csv")

# Resample the data to annual means
df = df.resample('Y').mean()

# Write the output CSV file
df.to_csv("co2_annual.csv", index=False)
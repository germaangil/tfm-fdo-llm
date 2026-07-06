import pandas as pd

# Read the input file
df = pd.read_csv("penguins_input.csv")

# Clean the data
df.dropna(inplace=True)

# Write the cleaned data to the output file
df.to_csv("penguins_clean.csv", index=False)
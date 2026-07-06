import pandas as pd

# Read the input CSV file
df = pd.read_csv("planets_clean_input.csv")

# Drop rows with missing 'mass' values
df.dropna(subset=['mass'], inplace=True)

# Save the cleaned data to a new CSV file
df.to_csv("planets_clean.csv", index=False)
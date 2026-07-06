import pandas as pd

# Read the input CSV file
df = pd.read_csv("iris_input.csv")

# Calculate the mean for each species
species_means = df.groupby('species').mean()

# Write the output CSV file
species_means.to_csv("iris_species_means.csv", index=False)
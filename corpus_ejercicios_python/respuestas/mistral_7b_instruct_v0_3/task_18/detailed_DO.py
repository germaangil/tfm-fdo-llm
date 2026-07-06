import pandas as pd

# Read the input CSV file
input_data = pd.read_csv('iris_input.csv')

# Calculate the mean for each species
grouped_data = input_data.groupby('species').mean()

# Write the output CSV file
grouped_data.to_csv('iris_species_means.csv', index=False)
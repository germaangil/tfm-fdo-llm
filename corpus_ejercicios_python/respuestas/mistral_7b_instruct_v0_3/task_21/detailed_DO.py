import pandas as pd

# Read the input CSV file
input_file = 'penguins_mass_input.csv'
data = pd.read_csv(input_file)

# Add a new column with body mass in kg (convert g to kg)
data['body_mass_kg'] = data['body_mass_g'] / 1000

# Write the output CSV file
output_file = 'penguins_mass_kg.csv'
data.to_csv(output_file, index=False)
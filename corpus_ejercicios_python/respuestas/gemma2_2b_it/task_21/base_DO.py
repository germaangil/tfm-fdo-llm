import pandas as pd

# Read the input CSV file
input_file = 'penguins_mass_input.csv'
df = pd.read_csv(input_file)

# Convert the 'body_mass_g' column to 'body_mass_kg'
df['body_mass_kg'] = df['body_mass_g'] * 0.001

# Save the transformed data to a new CSV file
output_file = 'penguins_mass_kg.csv'
df.to_csv(output_file, index=False)
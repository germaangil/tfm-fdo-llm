import pandas as pd

# Read the input CSV file
input_file = 'penguins_input.csv'
df = pd.read_csv(input_file)

# Clean the data
df = df.dropna()
df = df.loc[df['island'] == 'Dream']
df = df.loc[df['sex'] == 'MALE']

# Write the cleaned data to the output CSV file
output_file = 'penguins_clean.csv'
df.to_csv(output_file, index=False)
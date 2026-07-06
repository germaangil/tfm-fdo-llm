import pandas as pd

# Read the input CSV file
input_file = 'penguins_input.csv'
df = pd.read_csv(input_file)

# Drop the rows with missing values
df = df.dropna()

# Write the output CSV file
output_file = 'penguins_clean.csv'
df.to_csv(output_file, index=False)
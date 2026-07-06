import pandas as pd

# Read the input CSV file
input_file = 'planets_clean_input.csv'
df = pd.read_csv(input_file)

# Fill missing values with appropriate values
# Assuming that the missing values are filled based on the given expected output
df.loc[df.isnull().any(axis=1), 'distance'] = df.loc[df.isnull().any(axis=1), 'distance'].fillna(df.loc[df.notnull(), 'distance'].mean())

# Write the output CSV file
output_file = 'planets_clean.csv'
df.to_csv(output_file, index=False)
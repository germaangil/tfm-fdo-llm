import pandas as pd

# Load the input CSV file into a DataFrame
input_df = pd.read_csv('penguins_mass_input.csv')

# Create a new DataFrame with the same structure but with the correct column names and order
output_df = pd.DataFrame(input_df.columns.tolist(), index=input_df.index)

# Rename the columns in the output DataFrame to match those of the input DataFrame
output_df.rename(columns=input_df.columns, inplace=True)

# Save the output DataFrame to a new CSV file
output_df.to_csv('penguins_mass_kg.csv', index=False)
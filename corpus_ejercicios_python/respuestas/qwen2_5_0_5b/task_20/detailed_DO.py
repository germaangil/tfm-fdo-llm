import pandas as pd

# Load the input CSV file into a DataFrame
input_df = pd.read_csv('penguins_input.csv')

# Define the expected output CSV file name
output_file_name = 'penguins_clean.csv'

# Create a new DataFrame with only the relevant columns from the input DataFrame
output_df = input_df[['species', 'island', 'bill_length_mm', 'bill_depth_mm', 'flipper_length_mm', 'body_mass_g', 'sex']]

# Save the output DataFrame to a new CSV file
output_df.to_csv(output_file_name, index=False)

print(f"Output saved at {output_file_name}")
import pandas as pd

# Load the input data
input_data = pd.read_csv('penguins_input.csv')

# Define the expected output data
output_data = pd.read_csv('penguins_clean.csv')

# Rename the columns in the output data to match those in the input data
output_data.columns = ['species', 'island', 'bill_length_mm', 'bill_depth_mm', 'flipper_length_mm', 'body_mass_g', 'sex']

# Check if there are any missing values in the output data
missing_values = output_data.isnull().sum()
print("Number of missing values:", missing_values)

# Drop rows with at least one missing value
output_data.dropna(inplace=True)

# Save the output data back to a CSV file
output_data.to_csv('penguins_clean.csv', index=False)
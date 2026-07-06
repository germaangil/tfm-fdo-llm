import pandas as pd

# Load the input data
input_data = pd.read_csv('planets_clean_input.csv')

# Create the expected output data
output_data = pd.read_csv('planets_clean.csv')

# Rename the columns in the output data to match those in the input data
output_data.columns = ['method', 'number', 'orbital_period', 'mass', 'distance', 'year']

# Drop rows with missing 'mass' values
output_data.dropna(subset=['mass'], inplace=True)

# Save the output data back to a CSV file
output_data.to_csv('planets_clean_output.csv', index=False)
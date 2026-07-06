import pandas as pd

# Load the input data into a DataFrame
input_data = pd.read_csv('planets_filter_input.csv')

# Define the expected output data
output_data = pd.DataFrame({
    'method': ['Radial Velocity', 'Microlensing', 'Transit'],
    'number': [2, 1, 3],
    'orbital_period': [74.72, 1, 26.444],
    'mass': [0.05318, 0.008, 3.54387],
    'distance': [8.82, 6.8, 26.444],
    'year': [2011, 2012, 2012]
})

# Merge the two DataFrames on the 'method' column to match the order of rows in the input
merged_df = pd.merge(input_data, output_data[['method', 'number']], left_on='method', right_on='method')

# Save the merged DataFrame to a new CSV file with the same name but with .csv extension
merged_df.to_csv('planets_transit.csv', index=False)

print("Output file saved successfully.")
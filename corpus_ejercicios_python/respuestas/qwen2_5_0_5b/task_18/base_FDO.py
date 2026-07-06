import pandas as pd

# Read the input CSV file
input_file = 'iris_input.csv'
data = pd.read_csv(input_file)

# Write the transformed data to the output CSV file
output_file = 'iris_species_means.csv'
data.to_csv(output_file, index=False)
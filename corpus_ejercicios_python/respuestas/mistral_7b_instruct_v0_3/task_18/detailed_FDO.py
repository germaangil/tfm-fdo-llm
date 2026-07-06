import pandas as pd

# Read the input file
input_df = pd.read_csv('iris_input.csv')

# Group by species and calculate mean for numeric columns
grouped = input_df.groupby('species').mean().reset_index()

# Write the output file
output_df = grouped[['species', 'sepal_length', 'sepal_width', 'petal_length', 'petal_width']]
output_df.to_csv('iris_species_means.csv', index=False)
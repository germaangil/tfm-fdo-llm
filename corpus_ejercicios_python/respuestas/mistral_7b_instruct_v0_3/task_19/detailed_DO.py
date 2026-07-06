import pandas as pd

# Read the input CSV file
input_data = pd.read_csv('iris_filter_input.csv')

# Filter the dataframe to only include rows with 'setosa' as the species
output_data = input_data[input_data['species'] == 'setosa']

# Write the output CSV file
output_data.to_csv('iris_setosa.csv', index=False)
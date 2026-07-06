import pandas as pd

# Read the input data from the CSV file
input_data = pd.read_csv('mpg_bin_input.csv')

# Write the transformed data to the output CSV file
output_data = input_data[['name', 'horsepower']].rename(columns={'name': 'name', 'horsepower': 'hp_category'})
output_data.to_csv('mpg_hp_bins.csv', index=False)

print("Output data has been written successfully.")
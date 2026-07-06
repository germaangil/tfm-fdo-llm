import pandas as pd

# Read the input data from the CSV file
input_data = pd.read_csv('gdp_filter_input.csv')

# Filter the DataFrame to keep only the rows where 'gdp_usd' is strictly greater than the median of 'gdp_usd'
filtered_data = input_data[input_data['gdp_usd'] > input_data['gdp_usd'].median()]

# Write the filtered data back to a new CSV file
filtered_data.to_csv('gdp_filter_output.csv', index=False)
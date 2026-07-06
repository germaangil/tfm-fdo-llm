import pandas as pd

# Load the input data
input_data = pd.read_csv('gdp_filter_input.csv')

# Filter the data to keep only the rows where 'gdp_usd' is strictly greater than the median
filtered_data = input_data[input_data['gdp_usd'] > input_data['gdp_usd'].median()]

# Save the filtered data to a new CSV file
filtered_data.to_csv('gdp_filter_output.csv', index=False)
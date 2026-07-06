import pandas as pd

# Load the input data
input_data = pd.read_csv('planets_filter_input.csv')

# Filter the input data based on the 'method' column
filtered_data = input_data[input_data['method'] == 'Transit']

# Save the filtered data to a new CSV file
filtered_data.to_csv('planets_transit.csv', index=False)
import pandas as pd

# Read the input file
input_data = pd.read_csv('sunspots_input.csv', header=None, skiprows=1)
input_data.columns = ['YEAR', 'SUNACTIVITY']

# Calculate the differences
input_data['diff'] = input_data['SUNACTIVITY'].diff()

# Write the output file
output_data = input_data[['YEAR', 'SUNACTIVITY', 'diff']]
output_data.to_csv('sunspots_diff.csv', index=False, header=True)
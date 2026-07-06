import pandas as pd

input_file = 'linnerud_input.csv'
output_file = 'linnerud_ratio.csv'

# Read the input file
data = pd.read_csv(input_file)

# Calculate the 'situps_per_pulse' column
data['situps_per_pulse'] = data['Situps'] / data['Pulse']

# Write the output file
data.to_csv(output_file, index=False)
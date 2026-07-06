import pandas as pd

# Read input data
input_file = 'sunspots_input.csv'
df = pd.read_csv(input_file)

# Calculate the difference
df['diff'] = df['SUNACTIVITY'].diff()

# Write output data
output_file = 'sunspots_diff.csv'
df.to_csv(output_file, index=False)
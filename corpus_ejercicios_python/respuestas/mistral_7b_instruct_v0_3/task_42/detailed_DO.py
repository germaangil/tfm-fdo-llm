import pandas as pd

input_file = 'seattle_fill_input.csv'
output_file = 'seattle_filled.csv'

# Read the input file
df = pd.read_csv(input_file)

# Fill the missing values with the previous non-missing value
df.fillna(method='ffill', inplace=True)

# Write the output file
df.to_csv(output_file, index=False)
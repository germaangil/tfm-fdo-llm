import pandas as pd

# Read the input file
input_df = pd.read_csv('mpg_clean_input.csv', header=None)
input_df.columns = ['name', 'horsepower', 'mpg']

# Perform the transformation specified in the FDO metadata
input_df = input_df.dropna()
input_df['horsepower'] = input_df['horsepower'].astype(int)

# Write the output file
output_df = input_df.copy()
output_df.to_csv('mpg_clean.csv', index=False)
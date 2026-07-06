import pandas as pd

# Read input file
input_df = pd.read_csv('mpg_bin_input.csv')

# Define bins and labels
bins = [0, 75, 150, 300]
labels = ['low', 'medium', 'high']

# Perform binning
output_df = pd.cut(input_df['horsepower'], bins=bins, labels=labels, right=True)
output_df.columns = ['hp_category']

# Concatenate original and binned data
result_df = pd.concat([input_df, output_df], axis=1)

# Write output file
result_df.to_csv('mpg_hp_bins.csv', index=False)
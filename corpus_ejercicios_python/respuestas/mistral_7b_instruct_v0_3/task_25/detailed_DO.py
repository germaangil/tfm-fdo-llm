import pandas as pd

# Read the input CSV file
input_df = pd.read_csv('wine_input.csv', header=None, names=['alcohol', 'malic_acid', 'ash', 'magnesium'])

# Perform correlation analysis
corr_df = input_df.corr()

# Write the output CSV file
corr_df.to_csv('wine_corr.csv', index_label='feature', header=['alcohol', 'malic_acid', 'ash', 'magnesium'])
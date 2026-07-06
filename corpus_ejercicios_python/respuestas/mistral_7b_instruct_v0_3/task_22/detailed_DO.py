import pandas as pd

# Read the input CSV file
input_df = pd.read_csv('airpassengers_input.csv', header=None, names=['year', 'month', 'passengers'])

# Pivot the dataframe to the wide format
output_df = input_df.pivot(index='year', columns='month', values='passengers')

# Rename the columns to match the expected output format
output_df = output_df.rename(columns={'April': 'April', 'August': 'August', 'December': 'December',
                                       'February': 'February', 'January': 'January', 'July': 'July',
                                       'June': 'June', 'March': 'March', 'May': 'May', 'November': 'November',
                                       'October': 'October', 'September': 'September'})

# Write the output CSV file
output_df.to_csv('airpassengers_wide.csv', index=False)
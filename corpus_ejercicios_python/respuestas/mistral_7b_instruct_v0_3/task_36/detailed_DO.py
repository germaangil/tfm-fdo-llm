import pandas as pd

# Read the input CSV file
input_df = pd.read_csv('titanic_ct_input.csv', header=None)

# Perform the crosstab operation
output_df = pd.crosstab(input_df.iloc[:, 0], input_df.iloc[:, 1])

# Write the output CSV file
output_df.to_csv('titanic_crosstab.csv', index=False)
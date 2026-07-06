import pandas as pd

# Read the input CSV file
input_df = pd.read_csv('iris_melt_input.csv')

# Melt the dataframe to long format
long_df = pd.melt(input_df, id_vars=['species', 'measurement'], value_vars=input_df.columns[:-1])

# Write the output CSV file
long_df.to_csv('iris_long.csv', index=False)
import pandas as pd

# Read the input CSV file
input_df = pd.read_csv('iris_melt_input.csv')

# Write the transformed DataFrame to the output CSV file
output_df = input_df.melt(id_vars='species', var_name='measurement', value_name='value')
output_df.to_csv('iris_long.csv', index=False)
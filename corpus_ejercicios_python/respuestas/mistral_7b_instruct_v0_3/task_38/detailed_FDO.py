import pandas as pd

# Read the input file
df_input = pd.read_csv('iris_melt_input.csv')

# Melt the dataframe to long format
df_long = pd.melt(df_input, id_vars=['species'], var_name='measurement', value_name='value')

# Write the output file
df_long.to_csv('iris_long.csv', index=False)
import pandas as pd
import numpy as np

# Read input data
df = pd.read_csv('iris_melt_input.csv')

# Melt the data
df_long = df[['species', 'sepal_length', 'sepal_width', 'petal_length', 'petal_width']].melt(id_vars='species', var_name='measurement', value_name='value')

# Write output data
df_long.to_csv('iris_long.csv', index=False)
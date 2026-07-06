import pandas as pd
import numpy as np

# Read input data
iris_df = pd.read_csv('iris_melt_input.csv')

# Transform data
iris_df = iris_df[['species', 'sepal_length', 'sepal_width', 'petal_length', 'petal_width']]
iris_df = iris_df.melt(id_vars=['species'], var_name='measurement', value_name='value')

# Write output data
iris_df.to_csv('iris_long.csv', index=False)
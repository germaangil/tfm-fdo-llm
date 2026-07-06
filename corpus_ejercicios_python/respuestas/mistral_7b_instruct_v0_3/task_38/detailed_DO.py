import pandas as pd

# Read the input CSV file
input_df = pd.read_csv('iris_melt_input.csv')

# Melt the dataframe to long format
long_df = input_df.melt(id_vars=['species', 'sepal_length', 'sepal_width', 'petal_length', 'petal_width'],
                         var_name='measurement', value_name='value')

# Write the output CSV file
long_df.to_csv('iris_long.csv', index=False)
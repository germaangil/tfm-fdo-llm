import pandas as pd

def transform_data(input_file, output_file):
  df = pd.read_csv(input_file)
  df = df[['species', 'sepal_length', 'sepal_width', 'petal_length', 'petal_width']]
  df = df.rename(columns={'sepal_length': 'measurement', 'sepal_width': 'measurement', 'petal_length': 'measurement', 'petal_width': 'measurement'})
  df = df.melt(id_vars=['species'], var_name='measurement', value_name='value')
  df.to_csv(output_file, index=False)

transform_data('iris_melt_input.csv', 'iris_long.csv')
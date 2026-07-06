import pandas as pd

def transform_data(input_file, output_file):
  df = pd.read_csv(input_file)
  df = df[df['species'] == 'setosa']
  df.to_csv(output_file, index=False)

transform_data('iris_filter_input.csv', 'iris_setosa.csv')
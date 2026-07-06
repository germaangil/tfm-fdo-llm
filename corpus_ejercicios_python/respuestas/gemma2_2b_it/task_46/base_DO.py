import pandas as pd

def transform_data(input_file, output_file):
  df = pd.read_csv(input_file)
  df = df.rename(columns={'name': 'name', 'mpg': 'mpg', 'origin': 'origin', 'origin_europe': 'origin_europe', 'origin_japan': 'origin_japan', 'origin_usa': 'origin_usa'})
  df.to_csv(output_file, index=False)

transform_data('mpg_onehot_input.csv', 'mpg_onehot.csv')
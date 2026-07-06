import pandas as pd

def transform_data(input_file, output_file):
  df = pd.read_csv(input_file)
  df['cumulative'] = df['net_generation'].cumsum()
  df.to_csv(output_file, index=False)

transform_data('iowa_input.csv', 'iowa_cumulative.csv')
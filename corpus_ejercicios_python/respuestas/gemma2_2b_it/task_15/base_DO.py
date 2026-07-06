import pandas as pd

def transform_data(input_file, output_file):
  df = pd.read_csv(input_file)
  df['date'] = pd.to_datetime(df['date'])
  df['min'] = df['temperature'].min()
  df['max'] = df['temperature'].max()
  df.to_csv(output_file, index=False)

if __name__ == "__main__":
  input_file = 'temp_minmax_input.csv'
  output_file = 'temp_minmax_output.csv'
  transform_data(input_file, output_file)
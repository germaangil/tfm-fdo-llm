import pandas as pd

def transform_data(input_file, output_file):
  df = pd.read_csv(input_file)
  df = df.set_index('date')
  df = df.resample('Y').mean()
  df = df.reset_index()
  df.columns = ['year', 'temperature']
  df.to_csv(output_file, index=False)

transform_data('temp_mensual_input.csv', 'temp_anual_real.csv')
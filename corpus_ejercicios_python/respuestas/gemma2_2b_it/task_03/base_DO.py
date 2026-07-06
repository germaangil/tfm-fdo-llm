import pandas as pd

def transform_data(input_file):
  df = pd.read_csv(input_file)
  df = df.set_index('date')
  df = df.resample('M').sum()
  df = df.reset_index()
  df.columns = ['date', 'temperature']
  return df

if __name__ == "__main__":
  input_file = 'temp_diaria_real.csv'
  output_file = 'temp_mensual_real.csv'
  transformed_df = transform_data(input_file)
  transformed_df.to_csv(output_file, index=False)
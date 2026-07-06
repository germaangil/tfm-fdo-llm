import pandas as pd

def transform_data(input_file, output_file):
  df = pd.read_csv(input_file)
  df['year'] = pd.to_datetime(df['date']).dt.year
  df = df.groupby('year')['co2'].sum().reset_index()
  df = df.rename(columns={'co2': 'co2_annual'})
  df.to_csv(output_file, index=False)

if __name__ == "__main__":
  input_file = 'co2_input.csv'
  output_file = 'co2_annual.csv'
  transform_data(input_file, output_file)
import pandas as pd

def transform_data(input_file, output_file):
  df = pd.read_csv(input_file)
  df = df.rename(columns={'country': 'region', 'gdp_value': 'gdp_value'})
  df = df.groupby('region').sum().reset_index()
  df.to_csv(output_file, index=False)

transform_data('gdp_regiones_raw.csv', 'gdp_continentes_real.csv')
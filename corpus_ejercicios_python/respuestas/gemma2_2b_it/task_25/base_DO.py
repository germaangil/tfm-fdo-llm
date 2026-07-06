import pandas as pd

def transform_data(input_file, output_file):
  df = pd.read_csv(input_file)
  df = df.rename(columns={'alcohol': 'feature', 'malic_acid': 'alcohol', 'ash': 'malic_acid', 'magnesium': 'ash'})
  df = df.melt(id_vars=['feature'], var_name='feature', value_name='value')
  df.to_csv(output_file, index=False)

transform_data('wine_input.csv', 'wine_corr.csv')
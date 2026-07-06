import pandas as pd

def transform_data(input_file, output_file):
  df = pd.read_csv(input_file)
  df = df.rename(columns={'scope': 'scope'})
  df = df.drop_duplicates()
  df = df.sort_values(by=['scope'])
  df = df.reset_index(drop=True)
  df = df.loc[:, ['scope', 'gdp_usd']]
  df.to_csv(output_file, index=False)

if __name__ == "__main__":
  input_file = "world_gdp_input.csv"
  output_file = "world_gdp_total.csv"
  transform_data(input_file, output_file)
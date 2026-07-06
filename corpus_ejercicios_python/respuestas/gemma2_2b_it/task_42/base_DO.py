import pandas as pd

def transform_data(input_file):
  df = pd.read_csv(input_file)
  df.fillna(method='ffill', inplace=True)
  df.to_csv('seattle_filled.csv', index=False)

if __name__ == "__main__":
  transform_data('seattle_fill_input.csv')
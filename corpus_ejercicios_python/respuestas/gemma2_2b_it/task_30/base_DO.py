import pandas as pd

def transform_data(input_file, output_file):
  df = pd.read_csv(input_file)
  df = df.groupby('day')['tip'].sum().reset_index()
  df.to_csv(output_file, index=False)

transform_data('tips_agg_input.csv', 'tips_by_day.csv')
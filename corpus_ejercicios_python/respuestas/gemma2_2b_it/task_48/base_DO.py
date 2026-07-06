import pandas as pd

def transform_data(input_file, output_file):
  df = pd.read_csv(input_file)
  df['temp_centered'] = df['temp_max'] - df['temp_max'].mean()
  df.to_csv(output_file, index=False)

transform_data('seattle_center_input.csv', 'seattle_centered.csv')
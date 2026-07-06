import pandas as pd

def transform_data(input_file, output_file):
  df = pd.read_csv(input_file)
  df = df.groupby('origin')['mpg'].mean().reset_index()
  df.to_csv(output_file, index=False)

if __name__ == "__main__":
  input_file = "mpg_agg_input.csv"
  output_file = "mpg_by_origin.csv"
  transform_data(input_file, output_file)
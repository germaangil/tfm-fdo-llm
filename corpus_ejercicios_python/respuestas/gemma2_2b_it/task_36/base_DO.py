import pandas as pd

def transform_data(input_file, output_file):
  df = pd.read_csv(input_file)
  df = df.rename(columns={'survived': 'survived', 'class': 'class'})
  df = df.pivot_table(index=['survived'], columns=['class'], values='class')
  df.to_csv(output_file, index=False)

if __name__ == "__main__":
  input_file = "titanic_ct_input.csv"
  output_file = "titanic_crosstab.csv"
  transform_data(input_file, output_file)
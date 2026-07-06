import pandas as pd

def clean_data(input_file):
  df = pd.read_csv(input_file)
  df.dropna(subset=['species', 'island', 'bill_length_mm', 'bill_depth_mm', 'flipper_length_mm', 'body_mass_g', 'sex'], inplace=True)
  df.drop_duplicates(subset=['species', 'island', 'bill_length_mm', 'bill_depth_mm', 'flipper_length_mm', 'body_mass_g', 'sex'], inplace=True)
  return df

if __name__ == "__main__":
  input_file = "penguins_input.csv"
  output_file = "penguins_clean.csv"
  cleaned_df = clean_data(input_file)
  cleaned_df.to_csv(output_file, index=False)
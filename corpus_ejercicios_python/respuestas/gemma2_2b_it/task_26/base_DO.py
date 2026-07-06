import pandas as pd

def process_data(input_file, output_file):
  df = pd.read_csv(input_file)
  df['situps_per_pulse'] = df['Situps'] / df['Pulse']
  df.to_csv(output_file, index=False)

if __name__ == "__main__":
  input_file = 'linnerud_input.csv'
  output_file = 'linnerud_ratio.csv'
  process_data(input_file, output_file)
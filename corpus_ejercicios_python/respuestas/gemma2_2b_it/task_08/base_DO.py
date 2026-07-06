import pandas as pd

def transform_data(input_file, output_file):
  df = pd.read_csv(input_file)
  df['date'] = pd.to_datetime(df['date'])
  df['temperature_k'] = df['temperature_k'].astype(float)
  df['temperature_k'] = df['temperature_k'].interpolate()
  df.to_csv(output_file, index=False)

if __name__ == "__main__":
  input_file = 'noaa_missing_telemetry.csv'
  output_file = 'noaa_interpolated_telemetry.csv'
  transform_data(input_file, output_file)
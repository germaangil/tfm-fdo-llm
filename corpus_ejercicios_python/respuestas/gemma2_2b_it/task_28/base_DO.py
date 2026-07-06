import pandas as pd

def transform_data(input_file, output_file):
  df = pd.read_csv(input_file)
  df = df[df['method'].isin(['Transit', 'Radial Velocity'])]
  df = df.rename(columns={'number': 'number', 'orbital_period': 'orbital_period', 'mass': 'mass', 'distance': 'distance', 'year': 'year'})
  df.to_csv(output_file, index=False)

transform_data('planets_filter_input.csv', 'planets_transit.csv')
import pandas as pd

def read_input(input_file):
    return pd.read_csv(input_file)

def write_output(output_file, dataframe):
    with open(output_file, 'w') as f:
        dataframe.to_csv(f, index=False)

input_files = ['noaa_missing_telemetry.csv', 'noaa_interpolated_telemetry.csv']

for input_file in input_files:
    df = read_input(input_file)
    write_output(input_file.replace('.csv', '_interpolated.csv'), df)
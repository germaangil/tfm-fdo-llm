import pandas as pd

# Read the input CSV file
input_file = 'noaa_missing_telemetry.csv'
df_input = pd.read_csv(input_file)

# Write the output CSV file with interpolated temperatures
output_file = 'noaa_interpolated_telemetry.csv'
df_output = df_input.interpolate(method='linear')

# Save the output to the new file
df_output.to_csv(output_file, index=False)
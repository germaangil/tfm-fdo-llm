import pandas as pd

# Input data files
input_files = ['temp_celsius_raw.csv', 'temp_fahrenheit_real.csv']

# Output data file
output_file = 'temp_fahrenheit_output.csv'

# Create DataFrame from input files
df_input = pd.read_csv(input_files[0], sep=',', header=None, names=['date', 'temperature'])
df_output = pd.read_csv(output_file, sep=',', header=None, names=['date', 'temperature_f'])

# Merge the two DataFrames on date
merged_df = df_input.merge(df_output, on='date')

# Save the merged DataFrame to the output file
merged_df.to_csv(output_file, index=False)

print(f"Output saved at {output_file}")
import pandas as pd

input_file = 'temp_celsius_k_input.csv'
output_file = 'temp_kelvin_output.csv'

# Read the input file
df = pd.read_csv(input_file)

# Convert temperature from Celsius to Kelvin (add 273.15)
df['temperature_k'] = df['temperature'] + 273.15

# Write the output file
df.to_csv(output_file, index=False)
import pandas as pd

# Input data
input_files = ['temp_celsius_k_input.csv', 'temp_kelvin_output.csv']

# Output data
output_file = 'temp_kelvin_output.csv'

# Create DataFrame from input files
df = pd.read_csv(input_files[0], sep='\t')

# Rename columns to match expected output
df.columns = ['date', 'temperature']

# Convert temperature to Kelvin
df['temperature_k'] = df['temperature'] * 1000

# Save output DataFrame to CSV
df.to_csv(output_file, index=False)

print(f"Output saved at {output_file}")
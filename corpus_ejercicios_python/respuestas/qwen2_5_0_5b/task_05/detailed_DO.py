import pandas as pd

# Input data files
input_files = ['gdp_regiones_raw.csv']

# Expected output data file
output_file = 'gdp_continentes_real.csv'

# Create a DataFrame from the input files
df_input = pd.read_csv(input_files[0], sep='\t')

# Rename columns to match the expected output
df_output = df_input.rename(columns={'country': 'region', 'region': 'gdp_value'})

# Write the output DataFrame to the specified file
df_output.to_csv(output_file, index=False)

print(f"Output saved to {output_file}")
import pandas as pd

# Read the input CSV file
input_file = "world_gdp_input.csv"
df_input = pd.read_csv(input_file)

# Write the transformed data to the output CSV file
output_file = "world_gdp_total.csv"
df_output = df_input.copy()
df_output['scope'] = df_output['scope'].astype(str).str.replace(',', '').astype(int)
df_output['gdp_usd'] = df_output['gdp_usd'].astype(float)
df_output.to_csv(output_file, index=False)
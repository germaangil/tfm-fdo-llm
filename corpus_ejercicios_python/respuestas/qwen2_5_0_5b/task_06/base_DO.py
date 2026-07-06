import pandas as pd

# Read the input CSV file
input_file = "world_gdp_input.csv"
df_input = pd.read_csv(input_file)

# Write the transformed data to a new CSV file
output_file = "world_gdp_total.csv"
df_output = df_input.copy()
df_output['scope'] = 'Total'
df_output['gdp_usd'] = df_output['gdp_usd'].astype(float).sum()

# Save the output DataFrame back to a CSV file
df_output.to_csv(output_file, index=False)
print(f"Output saved to {output_file}")
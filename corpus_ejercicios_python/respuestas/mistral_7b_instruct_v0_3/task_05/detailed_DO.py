import pandas as pd

# Read the input CSV file
input_df = pd.read_csv('gdp_regiones_raw.csv', header=None)

# Rename the columns
input_df.columns = ['country', 'continent', 'gdp_value']

# Group by continent and sum the GDP values
grouped = input_df.groupby('continent')['gdp_value'].sum()

# Write the output CSV file
output_df = grouped.to_frame().T
output_df.to_csv('gdp_continentes_real.csv', index=False)
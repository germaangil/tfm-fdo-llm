import pandas as pd

# Read the input CSV file
input_file = 'world_gdp_input.csv'
data = pd.read_csv(input_file)

# Group the data by 'scope' and sum the 'gdp_usd'
total_gdp = data.groupby('scope')['gdp_usd'].sum()

# Write the output CSV file
output_file = 'world_gdp_total.csv'
total_gdp.to_csv(output_file, index=False)
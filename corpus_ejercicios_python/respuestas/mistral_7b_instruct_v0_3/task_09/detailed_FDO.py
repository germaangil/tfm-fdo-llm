import pandas as pd

# Read input files
world_gdp_names = pd.read_csv('world_gdp_names.csv', header=None)
world_gdp_codes = pd.read_csv('world_gdp_codes.csv', header=None)

# Perform inner join on 'code' column
merged_df = pd.merge(world_gdp_names, world_gdp_codes, on='code')

# Write output file
merged_df.to_csv('world_gdp_merged.csv', index=False)
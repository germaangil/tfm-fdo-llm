import pandas as pd

# Read input files
world_gdp_names = pd.read_csv("world_gdp_names.csv")
world_gdp_codes = pd.read_csv("world_gdp_codes.csv")

# Merge the dataframes
world_gdp_merged = pd.merge(world_gdp_names, world_gdp_codes, on='code', how='left')

# Write the output to a CSV file
world_gdp_merged.to_csv("world_gdp_merged.csv", index=False)
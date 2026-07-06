import pandas as pd
import numpy as np

# Read input files
world_gdp_names = pd.read_csv('world_gdp_names.csv')
world_gdp_codes = pd.read_csv('world_gdp_codes.csv')

# Merge the two dataframes
world_gdp_merged = pd.merge(world_gdp_names, world_gdp_codes, on='code', how='left')

# Write output to file
world_gdp_merged.to_csv('world_gdp_merged.csv', index=False)
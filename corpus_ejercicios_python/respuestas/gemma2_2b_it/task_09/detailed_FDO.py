import pandas as pd
import numpy as np

# Read input files
world_gdp_names = pd.read_csv('world_gdp_names.csv')
world_gdp_codes = pd.read_csv('world_gdp_codes.csv')

# Merge the two dataframes on the 'code' column
world_gdp_merged = world_gdp_names.merge(world_gdp_codes, on='code', how='inner')

# Save the merged dataframe to the output file
world_gdp_merged.to_csv('world_gdp_merged.csv', index=False)
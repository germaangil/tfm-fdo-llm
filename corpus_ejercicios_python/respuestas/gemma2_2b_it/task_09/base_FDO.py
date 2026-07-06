import pandas as pd

# Read the input CSV files
world_gdp_names = pd.read_csv('world_gdp_names.csv')
world_gdp_codes = pd.read_csv('world_gdp_codes.csv')

# Merge the two CSV files based on the 'code' column
merged_data = pd.merge(world_gdp_names, world_gdp_codes, on='code', how='inner')

# Write the merged data to a new CSV file
merged_data.to_csv('world_gdp_merged.csv', index=False)
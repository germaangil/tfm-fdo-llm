import pandas as pd

# Read the input files
df1 = pd.read_csv('world_gdp_names.csv')
df2 = pd.read_csv('world_gdp_codes.csv')

# Merge the dataframes based on the 'code' column
merged_df = df1.merge(df2, on='code')

# Write the output file
merged_df.to_csv('world_gdp_merged.csv', index=False)
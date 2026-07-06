import pandas as pd

# Input files
input_files = ['world_gdp_names.csv', 'world_gdp_codes.csv']

# Output file
output_file = 'world_gdp_merged.csv'

# Read in the input files
df_input = pd.read_csv(input_files[0], sep=',')
df_output = pd.read_csv(output_file, sep=',')

# Merge the two DataFrames on the 'code' column
merged_df = df_input.merge(df_output, on='code')

# Save the merged DataFrame to the output file
merged_df.to_csv(output_file, index=False)
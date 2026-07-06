import pandas as pd

# Read the input files
input_files = ['world_gdp_names.csv', 'world_gdp_codes.csv']

# Create a DataFrame from the input files
df_input = pd.read_csv(input_files[0], sep='\t')  # Assuming the CSV files have tab-separated values
df_output = pd.read_csv(input_files[1], sep='\t')

# Merge the two DataFrames on the 'code' column
merged_df = df_input.merge(df_output, on='code', how='inner')

# Write the merged DataFrame to a new CSV file
merged_df.to_csv('world_gdp_merged.csv', index=False)

print("Output file created successfully.")
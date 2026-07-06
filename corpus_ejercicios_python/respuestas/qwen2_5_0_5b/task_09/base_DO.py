import pandas as pd

# Read the input files
input_files = ['world_gdp_names.csv', 'world_gdp_codes.csv']

# Initialize an empty DataFrame to store the merged data
merged_data = pd.DataFrame()

# Loop through each input file and merge it with the merged_data DataFrame
for file_path in input_files:
    df = pd.read_csv(file_path)
    # Merge the DataFrame with the merged_data DataFrame on the 'code' column
    merged_data = pd.merge(merged_data, df, on='code', how='left')

# Write the merged DataFrame back to a new CSV file
merged_data.to_csv('world_gdp_merged.csv', index=False)

print("Output file created successfully.")
import pandas as pd

# Load the input data
input_data = pd.read_csv('world_gdp_names.csv')
output_data = pd.read_csv('world_gdp_codes.csv')

# Merge the two datasets based on the 'code' column
merged_data = pd.merge(input_data, output_data, on='code', how='inner')

# Save the merged data to a new CSV file
merged_data.to_csv('world_gdp_merged.csv', index=False)

print("Output file saved successfully.")
import pandas as pd

# Read the input data from the first CSV file
input_data = pd.read_csv('gdp_filter_input.csv')

# Write the transformed data to the output CSV file
output_data = input_data[['country', 'gdp_usd']].rename(columns={'country': 'country', 'gdp_usd': 'gdp_usd_transformed'}).to_csv('gdp_filter_output.csv', index=False)

print(output_data)
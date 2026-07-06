import pandas as pd

# Read input data
input_data = pd.read_csv('world_gdp_input.csv')

# Perform aggregation
total_gdp = input_data['gdp_usd'].sum()

# Create output dataframe with the aggregated value
output_data = pd.DataFrame({'scope': input_data['scope'].unique(), 'gdp_usd': [total_gdp]})

# Write output data to file
output_data.to_csv('world_gdp_total.csv', index=False)
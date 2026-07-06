import pandas as pd

# Read the input data from the CSV file
input_data = pd.read_csv('gdp_ranking_input.csv')

# Transform the data to the desired format
output_data = input_data.sort_values(by='gdp_usd', ascending=False).head(5)

# Write the transformed data back to the CSV file
output_data.to_csv('gdp_top5_output.csv', index=False)
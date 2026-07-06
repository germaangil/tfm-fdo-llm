import pandas as pd

# Read input file
input_df = pd.read_csv('gdp_ranking_input.csv')

# Sort the dataframe by 'gdp_usd' in descending order and keep only the top 5 rows
output_df = input_df.sort_values('gdp_usd', ascending=False).head(5)

# Write output file
output_df.to_csv('gdp_top5_output.csv', index=False)
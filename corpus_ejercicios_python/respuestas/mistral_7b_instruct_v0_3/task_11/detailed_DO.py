import pandas as pd

# Read the input CSV file
input_file = 'gdp_ranking_input.csv'
df = pd.read_csv(input_file)

# Filter the top 5 rows based on GDP_USD
top_5 = df.nlargest(5, 'gdp_usd')

# Write the output CSV file
output_file = 'gdp_top5_output.csv'
top_5.to_csv(output_file, index=False)
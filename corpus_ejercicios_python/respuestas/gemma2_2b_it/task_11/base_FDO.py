import pandas as pd

# Read the input CSV file
df = pd.read_csv("gdp_ranking_input.csv")

# Sort by GDP in descending order and select top 5 rows
top_5 = df.sort_values(by="gdp_usd", ascending=False).head(5)

# Write the output CSV file
top_5.to_csv("gdp_top5_output.csv", index=False)
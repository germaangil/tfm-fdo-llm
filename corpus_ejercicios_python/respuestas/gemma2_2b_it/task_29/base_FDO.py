import pandas as pd

# Read the input data
df = pd.read_csv("planets_rank_input.csv")

# Sort by 'orbital_period' in descending order and keep the top 10 rows
top_10 = df.sort_values(by='orbital_period', ascending=False).head(10)

# Write the output data
top_10.to_csv("planets_top10.csv", index=False)
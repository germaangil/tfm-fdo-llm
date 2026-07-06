import pandas as pd
import numpy as np

# Read input data
df = pd.read_csv("planets_rank_input.csv")

# Sort by 'orbital_period' in descending order and keep the top 10 rows
df_sorted = df.sort_values(by='orbital_period', ascending=False).head(10)

# Write output data
df_sorted.to_csv("planets_top10.csv", index=False)
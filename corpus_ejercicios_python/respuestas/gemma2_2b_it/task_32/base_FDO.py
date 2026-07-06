import pandas as pd

# Read the input CSV file
df = pd.read_csv("tips_pivot_input.csv")

# Pivot the data
pivot_df = df.pivot(index='day', columns='time', values='tip')

# Reset the index
pivot_df = pivot_df.reset_index()

# Write the output CSV file
pivot_df.to_csv("tips_pivot.csv", index=False)
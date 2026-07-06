import pandas as pd

# Read the input data
df = pd.read_csv("tips_agg_input.csv")

# Group by 'day' and calculate the mean of 'tip'
grouped_df = df.groupby('day')['tip'].mean()

# Write the output to a CSV file
grouped_df.to_csv("tips_by_day.csv", index=False)
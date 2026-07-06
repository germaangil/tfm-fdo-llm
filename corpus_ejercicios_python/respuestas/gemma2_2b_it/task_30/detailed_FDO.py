import pandas as pd
import numpy as np

# Read input data
df = pd.read_csv('tips_agg_input.csv')

# Group by 'day' and calculate the mean of 'tip'
grouped_df = df.groupby('day')['tip'].mean()

# Create output dataframe
output_df = pd.DataFrame({'day': grouped_df.index, 'tip': grouped_df.values})

# Write output to file
output_df.to_csv('tips_by_day.csv', index=False)
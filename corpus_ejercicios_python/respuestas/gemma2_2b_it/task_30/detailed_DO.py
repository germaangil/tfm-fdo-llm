import pandas as pd
import numpy as np

# Read input data
df = pd.read_csv('tips_agg_input.csv')

# Group by day and calculate the average tip
tips_by_day = df.groupby('day')['tip'].mean()

# Write output data
tips_by_day.to_csv('tips_by_day.csv', index=False)
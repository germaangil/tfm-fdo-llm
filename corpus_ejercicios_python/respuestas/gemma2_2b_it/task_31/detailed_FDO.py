import pandas as pd
import numpy as np

# Read input data
df = pd.read_csv("tips_ratio_input.csv")

# Calculate tip percentage
df['tip_pct'] = df['tip'] / df['total_bill']

# Write output data
df.to_csv("tips_pct.csv", index=False)
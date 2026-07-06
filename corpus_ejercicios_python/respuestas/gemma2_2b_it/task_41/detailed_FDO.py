import pandas as pd
import numpy as np

# Read input data
df = pd.read_csv("stocks_input.csv")

# Calculate pct_change
df['pct_change'] = np.where(df.index == 0, np.nan, (df['price'] - df['price'].shift(1)) / df['price'].shift(1) - 1)

# Write output data
df.to_csv("stocks_pct.csv", index=False)
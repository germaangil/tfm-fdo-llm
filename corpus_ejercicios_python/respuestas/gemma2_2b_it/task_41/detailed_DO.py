import pandas as pd
import numpy as np

# Read input data
stocks_df = pd.read_csv('stocks_input.csv')

# Calculate percentage change
stocks_df['pct_change'] = stocks_df['price'].pct_change()

# Write output data
stocks_df.to_csv('stocks_pct.csv', index=False)
import pandas as pd
import numpy as np

# Read input data
input_df = pd.read_csv('tips_pivot_input.csv')

# Pivot the data
pivot_df = input_df.pivot(index='day', columns='time', values='tip').reset_index()

# Write output data
pivot_df.to_csv('tips_pivot.csv', index=False)
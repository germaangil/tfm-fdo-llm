import pandas as pd
import numpy as np

# Read input data
df = pd.read_csv('tips_qcut_input.csv')

# Calculate quartiles
df['bill_quartile'] = pd.qcut(df['total_bill'], q=4, labels=['Q1', 'Q2', 'Q3', 'Q4'])

# Write output data
df.to_csv('tips_quartiles.csv', index=False)
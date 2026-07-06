import pandas as pd
import numpy as np

# Read input data
df = pd.read_csv('bcancer_input.csv')

# Calculate statistics
df_stats = df[['mean radius', 'mean texture', 'mean area']].describe()

# Write output data
df_stats.to_csv('bcancer_stats.csv', index=False)
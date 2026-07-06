import pandas as pd
import numpy as np

# Read input data
df = pd.read_csv('sunspots_input.csv')

# Calculate the difference
df['diff'] = df['SUNACTIVITY'].diff()
df.fillna(value=np.nan, inplace=True)

# Write output data
df.to_csv('sunspots_diff.csv', index=False)
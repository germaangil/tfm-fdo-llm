import pandas as pd
import numpy as np

# Read input data
df = pd.read_csv('mpg_clean_input.csv')

# Transform data
df['mpg'] = df['mpg'].astype(float)

# Write output data
df.to_csv('mpg_clean.csv', index=False)
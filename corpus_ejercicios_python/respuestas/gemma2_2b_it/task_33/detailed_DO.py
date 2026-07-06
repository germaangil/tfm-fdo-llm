import pandas as pd
import numpy as np

# Read input data
df = pd.read_csv('mpg_agg_input.csv')

# Group by origin and calculate average mpg
mpg_by_origin = df.groupby('origin')['mpg'].mean()

# Write output data
mpg_by_origin.to_csv('mpg_by_origin.csv', index=False)
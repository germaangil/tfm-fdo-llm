import pandas as pd
import numpy as np

# Read input data
df = pd.read_csv('co2_input.csv')

# Calculate annual means
df['year'] = pd.to_datetime(df['date']).dt.year
df = df.groupby(['year'])['co2'].mean().reset_index()

# Write output data
df.to_csv('co2_annual.csv', index=False)
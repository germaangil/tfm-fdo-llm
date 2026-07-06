import pandas as pd
import numpy as np

# Read the input data
df = pd.read_csv("airpassengers_input.csv")

# Pivot the data
df_wide = df.pivot(index='year', columns='month', values='passengers')

# Write the output data
df_wide.to_csv("airpassengers_wide.csv", index=False)
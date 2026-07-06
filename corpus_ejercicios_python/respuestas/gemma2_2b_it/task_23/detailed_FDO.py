import pandas as pd
import numpy as np

# Read input data
df = pd.read_csv("diabetes_input.csv")

# Calculate min-max normalization
df['target_minmax'] = (df['target'] - df['target'].min()) / (df['target'].max() - df['target'].min())

# Save output data
df.to_csv("diabetes_norm.csv", index=False)
import pandas as pd
import numpy as np

# Read the input data
df = pd.read_csv("diabetes_input.csv")

# Calculate the min and max values for the 'target' column
df['target_minmax'] = (df['target'] - df['target'].min()) / (df['target'].max() - df['target'].min())

# Save the output data
df.to_csv("diabetes_norm.csv", index=False)
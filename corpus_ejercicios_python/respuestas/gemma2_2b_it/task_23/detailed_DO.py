import pandas as pd
import numpy as np

# Read the input data
df = pd.read_csv('diabetes_input.csv')

# Normalize the target variable
df['target_minmax'] = df['target'].apply(lambda x: (x - df['target'].min()) / (df['target'].max() - df['target'].min()))

# Save the output data
df.to_csv('diabetes_norm.csv', index=False)
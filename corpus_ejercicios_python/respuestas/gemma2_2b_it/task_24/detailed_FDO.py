import pandas as pd
import numpy as np

# Read input data
input_df = pd.read_csv('bcancer_input.csv')

# Calculate descriptive statistics
input_df.describe(include='all')

# Create output dataframe
output_df = pd.DataFrame({
    'column': input_df.columns,
    'mean': input_df.mean(),
    'std': input_df.std(),
    'min': input_df.min(),
    'max': input_df.max()
})

# Write output to file
output_df.to_csv('bcancer_stats.csv', index=False)
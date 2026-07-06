import pandas as pd
import numpy as np
from pandas import cut

# Read the input data
df = pd.read_csv('mpg_bin_input.csv')

# Define the bin edges and labels
bins = [0, 75, 150, 300]
labels = ['low', 'medium', 'high']

# Apply the binning function
df['hp_category'] = pd.cut(df['horsepower'], bins=bins, labels=labels, right=True)

# Write the output data
df.to_csv('mpg_hp_bins.csv', index=False)
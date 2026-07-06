import pandas as pd
import numpy as np

# Read input data
wine_data = pd.read_csv('wine_input.csv')

# Calculate correlations
wine_corr = wine_data.corr()

# Write output data
wine_corr.to_csv('wine_corr.csv', index=False)
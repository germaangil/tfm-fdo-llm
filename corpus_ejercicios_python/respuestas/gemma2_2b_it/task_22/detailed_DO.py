import pandas as pd
import numpy as np

# Read input data
airpassengers_df = pd.read_csv('airpassengers_input.csv')

# Create the output dataframe
airpassengers_wide_df = airpassengers_df.melt(id_vars=['year'], var_name='month', value_name='passengers')

# Write output to file
airpassengers_wide_df.to_csv('airpassengers_wide.csv', index=False)
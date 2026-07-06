import pandas as pd

# Read input data
data = pd.read_csv('iowa_input.csv')

# Perform cumulative sum on 'net_generation' column
data['cumulative'] = data['net_generation'].cumsum()

# Write output data
data.to_csv('iowa_cumulative.csv', index=False)
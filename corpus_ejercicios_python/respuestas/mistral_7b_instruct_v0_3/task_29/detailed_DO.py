import pandas as pd

# Read the input data file
input_data = pd.read_csv('planets_rank_input.csv', names=['method', 'number', 'orbital_period', 'mass', 'distance', 'year'])

# Perform the transformation to get the top 10 rows
top_10 = input_data.sort_values(['orbital_period', 'mass'], ascending=False).head(10)

# Write the output data file
top_10.to_csv('planets_top10.csv', index=False)
import pandas as pd
import numpy as np

# Read input data
planets_rank_input = pd.read_csv('planets_rank_input.csv')

# Sort by orbital period
planets_rank_input = planets_rank_input.sort_values(by=['orbital_period'])

# Select top 10
planets_top10 = planets_rank_input.head(10)

# Write output data
planets_top10.to_csv('planets_top10.csv', index=False)
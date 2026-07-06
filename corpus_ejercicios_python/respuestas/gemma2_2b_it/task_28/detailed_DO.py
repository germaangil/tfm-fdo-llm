import pandas as pd
import numpy as np

# Read input data
planets_filter_data = pd.read_csv('planets_filter_input.csv')

# Filter for Transit data
transit_data = planets_filter_data[planets_filter_data['method'] == 'Transit']

# Write output data
transit_data.to_csv('planets_transit.csv', index=False)
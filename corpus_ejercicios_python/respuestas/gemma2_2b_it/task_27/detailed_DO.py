import pandas as pd
import numpy as np

# Read input data
planets_clean_data = pd.read_csv('planets_clean_input.csv')

# Write output data
planets_clean_data.to_csv('planets_clean.csv', index=False)
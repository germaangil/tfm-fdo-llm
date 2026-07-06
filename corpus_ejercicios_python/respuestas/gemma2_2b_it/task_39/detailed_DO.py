import pandas as pd
import numpy as np

# Read input data
co2_data = pd.read_csv('co2_input.csv')

# Group by year and calculate the average CO2
co2_annual = co2_data.groupby('year')['co2'].mean()

# Write output data
co2_annual.to_csv('co2_annual.csv', index=False)
import pandas as pd
import numpy as np

# Read input data
gdp_regiones_df = pd.read_csv('gdp_regiones_raw.csv')

# Group by region and calculate the sum of GDP values
gdp_continentes_df = gdp_regiones_df.groupby('region')['gdp_value'].sum().reset_index()

# Write output data
gdp_continentes_df.to_csv('gdp_continentes_real.csv', index=False)
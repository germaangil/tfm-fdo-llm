import pandas as pd
import numpy as np
from pandas.io.parsers import read_csv

# Read input data
df = read_csv("gdp_filter_input.csv")

# Calculate the median GDP
median_gdp = df['gdp_usd'].median()

# Filter the data
df_filtered = df[df['gdp_usd'] > median_gdp]

# Write the output data
df_filtered.to_csv("gdp_filter_output.csv", index=False)
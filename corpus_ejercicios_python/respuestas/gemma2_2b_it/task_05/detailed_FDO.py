import pandas as pd
import numpy as np

# Read the input data
df = pd.read_csv("gdp_regiones_raw.csv")

# Aggregate the data by continent
df = df.groupby("region")["gdp_value"].sum().reset_index()

# Write the output data
df.to_csv("gdp_continentes_real.csv", index=False)
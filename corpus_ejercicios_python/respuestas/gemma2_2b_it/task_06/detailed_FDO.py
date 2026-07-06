import pandas as pd
import numpy as np

# Read input data
df_input = pd.read_csv("world_gdp_input.csv")

# Aggregate the data
df_output = df_input.groupby('scope').sum().reset_index()

# Write output data
df_output.to_csv("world_gdp_total.csv", index=False)
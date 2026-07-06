import pandas as pd

# Read input data
world_gdp_input = pd.read_csv("world_gdp_input.csv")

# Calculate the total GDP for each scope
world_gdp_total = world_gdp_input.groupby("scope")["gdp_usd"].sum().reset_index()

# Write output data
world_gdp_total.to_csv("world_gdp_total.csv", index=False)
import pandas as pd

# Read the input CSV file
df = pd.read_csv("gdp_regiones_raw.csv")

# Group by region and sum the 'gdp_value'
grouped_df = df.groupby("region")["gdp_value"].sum().reset_index()

# Write the output CSV file
grouped_df.to_csv("gdp_continentes_real.csv", index=False)
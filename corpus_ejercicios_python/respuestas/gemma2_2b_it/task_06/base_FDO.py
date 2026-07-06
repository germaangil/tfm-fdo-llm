import pandas as pd

# Read the input CSV file
df = pd.read_csv("world_gdp_input.csv")

# Transform the data and write to the output CSV file
df[['scope', 'gdp_usd']] = df[['scope', 'gdp_usd']].apply(lambda x: x.astype(str).str.strip(), axis=1)
df = df.drop_duplicates()
df.to_csv("world_gdp_total.csv", index=False)
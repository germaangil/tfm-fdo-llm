import pandas as pd

# Read input CSV file
df = pd.read_csv("gdp_to_parquet_input.csv")

# Write to parquet file
df.to_parquet("gdp_output.parquet", index=False)
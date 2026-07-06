import pandas as pd
import pyarrow.parquet as pq

# Read input CSV
df = pd.read_csv("gdp_to_parquet_input.csv")

# Write output parquet
pq.write_table(df, "gdp_output.parquet")
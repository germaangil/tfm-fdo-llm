import pandas as pd
import pyarrow.parquet as pq

# Read input data
df = pd.read_csv("gdp_to_parquet_input.csv")

# Write output data
pq.write_table(df, "gdp_output.parquet")
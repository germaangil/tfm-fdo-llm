import pandas as pd
import pyarrow.parquet as pq

# Read the input CSV file
df = pd.read_csv("gdp_to_parquet_input.csv")

# Write the DataFrame to a Parquet file
pq.write_table(df, "gdp_output.parquet")
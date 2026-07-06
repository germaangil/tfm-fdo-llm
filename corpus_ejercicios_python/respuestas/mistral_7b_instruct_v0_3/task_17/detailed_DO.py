import pandas as pd

# Read the input CSV file
input_df = pd.read_csv('gdp_to_parquet_input.csv', header=None)

# Set column names
input_df.columns = ['country', 'code', 'gdp_usd']

# Write the output Parquet file
input_df.to_parquet('gdp_output.parquet')
import pandas as pd

# Read the input CSV file
input_df = pd.read_csv('gdp_to_parquet_input.csv', header=None)

# Rename the columns
input_df.columns = ['country', 'code', 'gdp_usd']

# Convert the data to the expected format
output_df = input_df[1:]  # Skip the header row

# Write the output Parquet file
output_df.to_parquet('gdp_output.parquet', engine='pyarrow')
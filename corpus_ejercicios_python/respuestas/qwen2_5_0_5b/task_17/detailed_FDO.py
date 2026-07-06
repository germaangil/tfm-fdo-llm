import pandas as pd
import parqwrite

# Load the input data
input_df = pd.read_csv('gdp_to_parquet_input.csv')

# Convert to Parquet format
output_df = input_df.to_parquet('gdp_output.parquet')

# Save the output DataFrame to a new Parquet file
with open('gdp_output.parquet', 'wb') as f:
    parqwrite.write(f, output_df)

print("Output saved successfully.")
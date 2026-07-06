import pandas as pd

def transform_and_write(input_file, output_file):
    # Read the input CSV file
    df = pd.read_csv(input_file)

    # Transform the DataFrame to match the expected output format
    transformed_df = df.rename(columns={'country': 'country', 'code': 'code', 'gdp_usd': 'gdp_usd'})
    
    # Write the transformed DataFrame to a Parquet file
    transformed_df.to_parquet(output_file, engine='pyarrow')

# Example usage:
transform_and_write('gdp_to_parquet_input.csv', 'gdp_output.parquet')
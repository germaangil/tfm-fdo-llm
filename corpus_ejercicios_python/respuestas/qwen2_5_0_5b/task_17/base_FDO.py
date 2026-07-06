import pandas as pd
from pyarrow import parquet
from pyarrow.parquet import ParquetWriter

def transform_and_write(input_file, output_file):
    # Load the input DataFrame
    df = pd.read_csv(input_file)

    # Create a writer object for writing to Parquet files
    writer = ParquetWriter(output_file, 'application/vnd.apache.parquet')

    # Write the DataFrame to the Parquet file with no index
    writer.write_table(df)

    print(f"Output written successfully to {output_file}")

# Example usage:
transform_and_write('gdp_to_parquet_input.csv', 'gdp_output.parquet')
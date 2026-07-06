import pandas as pd
import os

def transform_and_write(input_file, output_file):
    # Load the input CSV file
    df = pd.read_csv(input_file)

    # Write the DataFrame to an Excel file with specific column and dtype preservation
    df.to_excel(output_file, index=False, header=True, sheet_name='Sheet1')

# Example usage:
transform_and_write('gdp_excel_input.csv', 'gdp_output.xlsx')
import pandas as pd

# Read the input CSV file
input_df = pd.read_csv('gdp_excel_input.csv', header=None)

# Set column names for the DataFrame
input_df.columns = ['country', 'code', 'gdp_usd']

# Transform the DataFrame to the expected output format
output_df = input_df

# Write the output DataFrame to an XLSX file
output_df.to_excel('gdp_output.xlsx', index=False)
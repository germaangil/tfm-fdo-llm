import pandas as pd

# Read the input CSV file
input_df = pd.read_csv('gdp_excel_input.csv')

# Write the output XLSX file
output_df = input_df.set_index('country')
output_df.to_excel('gdp_output.xlsx', index=False)
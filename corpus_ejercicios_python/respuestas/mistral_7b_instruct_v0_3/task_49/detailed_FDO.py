import pandas as pd

# Read the input CSV file
input_df = pd.read_csv('gdp_excel_input.csv', index_col=False)

# Write the output Excel file
output_df = input_df.copy()  # Ensure the output dataframe is a copy
output_df.to_excel('gdp_output.xlsx', index=False)
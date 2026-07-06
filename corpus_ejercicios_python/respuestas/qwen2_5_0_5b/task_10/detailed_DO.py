import pandas as pd

# Input data file path
input_file = "gdp_filter_input.csv"

# Output data file path
output_file = "gdp_filter_output.csv"

# Read the input file
df_input = pd.read_csv(input_file)

# Write the output file with exact same structure and content
df_output = df_input.copy()
df_output.columns = ['country', 'gdp_usd']  # Preserves original column names
df_output.to_csv(output_file, index=False)  # Writes to the output file
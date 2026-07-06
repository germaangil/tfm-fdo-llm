import pandas as pd

# Input data
input_files = ['gdp_ranking_input.csv']

# Output data
output_file = 'gdp_top5_output.csv'

# Read all input files into a list of DataFrames
df_list = [pd.read_csv(file) for file in input_files]

# Concatenate the DataFrames vertically to create a single DataFrame with the expected structure
combined_df = pd.concat(df_list, ignore_index=True)

# Rename columns if necessary
combined_df.columns = combined_df.columns.droplevel(0).rename(columns={'country': 'country', 'gdp_usd': 'gdp_usd'})

# Save the result to the specified output file
combined_df.to_csv(output_file, index=False)
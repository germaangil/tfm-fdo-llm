import pandas as pd

# Input data
input_files = ['iowa_input.csv']

# Output data
output_file = 'iowa_cumulative.csv'

# Read all input files into a list of DataFrames
df_list = [pd.read_csv(file) for file in input_files]

# Concatenate the DataFrames to create the final DataFrame
final_df = pd.concat(df_list)

# Save the concatenated DataFrame to the specified output file
final_df.to_csv(output_file, index=False)
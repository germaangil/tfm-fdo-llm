import pandas as pd

# Read the input file
input_file = 'planets_filter_input.csv'
df_input = pd.read_csv(input_file)

# Filter the DataFrame to keep only the rows where 'method' is equal to 'Transit'
filtered_df = df_input[df_input['method'] == 'Transit']

# Write the filtered DataFrame to the output file
output_file = 'planets_transit.csv'
filtered_df.to_csv(output_file, index=False)
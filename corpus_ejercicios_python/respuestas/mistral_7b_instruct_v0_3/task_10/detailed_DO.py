import pandas as pd

input_file = 'gdp_filter_input.csv'
output_file = 'gdp_filter_output.csv'

# Read the input file
df = pd.read_csv(input_file)

# Filter the dataframe based on the condition that the 'gdp_usd' value is greater than 10000000000000
filtered_df = df[df['gdp_usd'] > 10000000000000]

# Write the filtered dataframe to the output file
filtered_df.to_csv(output_file, index=False)
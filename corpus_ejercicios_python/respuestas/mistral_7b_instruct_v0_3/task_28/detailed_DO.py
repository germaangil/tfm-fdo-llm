import pandas as pd

# Read the input CSV file
input_file = 'planets_filter_input.csv'
df = pd.read_csv(input_file)

# Filter the dataframe based on the 'method' column
filtered_df = df[df['method'] == 'Transit']

# Write the output CSV file
output_file = 'planets_transit.csv'
filtered_df.to_csv(output_file, index=False)
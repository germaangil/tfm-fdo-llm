import pandas as pd

# Read the input CSV file
input_file = 'sunspots_input.csv'
df_input = pd.read_csv(input_file)

# Create the output DataFrame with the desired transformation
output_df = df_input.copy()
output_df['diff'] = output_df['SUNACTIVITY'].apply(lambda x: x - output_df['SUNACTIVITY'].shift(1))

# Write the transformed data to the output CSV file
output_file = 'sunspots_diff.csv'
output_df.to_csv(output_file, index=False)
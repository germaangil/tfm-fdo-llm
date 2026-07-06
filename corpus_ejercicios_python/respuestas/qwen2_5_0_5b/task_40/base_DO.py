import pandas as pd

# Read the input CSV file
input_file = 'sunspots_input.csv'
df_input = pd.read_csv(input_file)

# Create the output DataFrame with transformed data
output_df = df_input.copy()
output_df['diff'] = df_input['SunActivity'].diff()

# Write the output DataFrame to a new CSV file
output_file = 'sunspots_diff.csv'
output_df.to_csv(output_file, index=False)
print(f"Output saved to {output_file}")
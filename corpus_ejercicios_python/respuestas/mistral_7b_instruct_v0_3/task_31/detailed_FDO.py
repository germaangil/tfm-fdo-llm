import pandas as pd

# Read input file
input_df = pd.read_csv('tips_ratio_input.csv')

# Calculate tip_pct column
input_df['tip_pct'] = input_df['tip'] / input_df['total_bill']

# Write output file
output_df = input_df
output_df.to_csv('tips_pct.csv', index=False)
import pandas as pd

# Read the input CSV file
input_df = pd.read_csv('tips_ratio_input.csv')

# Calculate tip percentage (tip_pct)
input_df['tip_pct'] = input_df['tip'] / input_df['total_bill']

# Write the output CSV file
output_df = input_df[['total_bill', 'tip', 'sex', 'smoker', 'day', 'time', 'size', 'tip_pct']]
output_df.to_csv('tips_pct.csv', index=False)
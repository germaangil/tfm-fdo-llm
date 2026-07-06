import pandas as pd

# Read input file
input_df = pd.read_csv('tips_qcut_input.csv', header=None, names=['total_bill', 'tip'])

# Perform transformation
qcut_df = input_df.copy()
qcut_df['bill_quartile'] = pd.qcut(qcut_df['total_bill'], q=4, labels=['Q1', 'Q2', 'Q3', 'Q4'])

# Write output file
output_df = qcut_df[['total_bill', 'tip', 'bill_quartile']]
output_df.to_csv('tips_quartiles.csv', index=False)
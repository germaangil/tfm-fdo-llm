import pandas as pd
import numpy as np

# Read input data
input_df = pd.read_csv('tips_qcut_input.csv')

# Calculate quartiles
input_df['bill_quartile'] = input_df[['total_bill', 'tip']].quantile([0.25, 0.5, 0.75])

# Write output data
input_df.to_csv('tips_quartiles.csv', index=False)
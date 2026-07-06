import pandas as pd

# Read input data
input_data = pd.read_csv('tips_agg_input.csv')

# Group by day and compute mean of tip
output_data = input_data.groupby('day')['tip'].mean()

# Write output data to file
output_data.to_csv('tips_by_day.csv', index=False)
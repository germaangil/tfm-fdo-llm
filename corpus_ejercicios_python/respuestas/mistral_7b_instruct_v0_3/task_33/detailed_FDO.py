import pandas as pd

# Read input data
input_data = pd.read_csv('mpg_agg_input.csv')

# Group by 'origin' and compute the mean 'mpg' per origin
grouped = input_data.groupby('origin')['mpg'].mean()

# Write output data
output_data = pd.DataFrame(grouped, columns=['origin', 'mpg'])
output_data.to_csv('mpg_by_origin.csv', index=False)
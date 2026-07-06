import pandas as pd
from scipy.stats import quantile

# Read the input CSV file
input_df = pd.read_csv('tips_qcut_input.csv', header=None)
input_df.columns = ['total_bill', 'tip']

# Calculate the quartiles
q1 = quantile(input_df['total_bill'], 0.25)
q2 = quantile(input_df['total_bill'], 0.50)
q3 = quantile(input_df['total_bill'], 0.75)

# Create a new column with bill_quartile
input_df['bill_quartile'] = np.where(input_df['total_bill'] < q1, 'Q1',
                                      np.where(input_df['total_bill'] < q2, 'Q2',
                                               np.where(input_df['total_bill'] < q3, 'Q3', 'Q4')))

# Set the new shape and columns for the output DataFrame
output_df = input_df[['total_bill', 'tip', 'bill_quartile']]
output_df.shape = (len(input_df), 3)
output_df.columns = ['total_bill', 'tip', 'bill_quartile']

# Write the output CSV file
output_df.to_csv('tips_quartiles.csv', index=False)
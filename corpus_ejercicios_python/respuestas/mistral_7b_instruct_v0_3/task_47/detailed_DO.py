import pandas as pd

# Read the input CSV file
input_df = pd.read_csv('tips_qcut_input.csv', header=None, skiprows=1)

# Calculate the quartiles
q1 = input_df.iloc[:, 0].quantile(0.25)
q2 = input_df.iloc[:, 0].quantile(0.50)
q3 = input_df.iloc[:, 0].quantile(0.75)

# Create a new column with bill_quartile
input_df[3] = np.where(input_df.iloc[:, 0] < q1, 'Q1',
                       np.where(input_df.iloc[:, 0] < q2, 'Q2',
                                np.where(input_df.iloc[:, 0] < q3, 'Q3', 'Q4')))

# Write the output CSV file
output_df = input_df.rename(columns={0: 'total_bill', 1: 'tip', 2: 'bill_quartile'})
output_df.to_csv('tips_quartiles.csv', index=False)
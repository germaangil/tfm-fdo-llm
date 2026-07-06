import pandas as pd

# Read the input file
input_df = pd.read_csv('stocks_input.csv')

# Calculate the percentage change in 'price' column
input_df['pct_change'] = input_df['price'].pct_change()

# Fill NaN values at the first row
input_df.iloc[0, 3] = 0

# Write the output file
output_df.to_csv('stocks_pct.csv', index=False)
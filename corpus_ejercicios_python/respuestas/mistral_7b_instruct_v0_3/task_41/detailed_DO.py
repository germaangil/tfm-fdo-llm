import pandas as pd

# Read the input CSV file
input_df = pd.read_csv('stocks_input.csv')

# Calculate the percentage change in 'price' column
input_df['pct_change'] = input_df['price'].pct_change()

# Write the output CSV file
output_df = input_df[['symbol', 'date', 'price', 'pct_change']]
output_df.to_csv('stocks_pct.csv', index=False)
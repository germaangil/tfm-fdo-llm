import pandas as pd

# Read the input CSV file
input_df = pd.read_csv('stocks_input.csv')

# Create the output DataFrame with the transformed data
output_df = pd.DataFrame({
    'symbol': input_df['symbol'],
    'date': input_df['date'],
    'price': input_df['price'],
    'pct_change': input_df['price'].pct_change()
})

# Write the output DataFrame to a new CSV file
output_df.to_csv('stocks_pct.csv', index=False)
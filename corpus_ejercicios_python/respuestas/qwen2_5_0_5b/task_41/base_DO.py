import pandas as pd

# Read the input CSV file
input_data = pd.read_csv('stocks_input.csv')

# Write the transformed data to a new CSV file
output_data = input_data[['symbol', 'date', 'price']].rename(columns={'symbol': 'symbol_1', 'date': 'date_1', 'price': 'price_1'}).assign(pct_change=lambda x: x['price_1'].apply(lambda y: (y - x['price_1'].shift(1)) / x['price_1'].shift(1))).reset_index(drop=True)

# Save the output DataFrame to a new CSV file
output_data.to_csv('stocks_pct.csv', index=False)
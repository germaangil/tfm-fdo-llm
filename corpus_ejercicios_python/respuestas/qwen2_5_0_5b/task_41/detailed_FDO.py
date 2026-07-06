import pandas as pd

# Load the input CSV file into a DataFrame
input_df = pd.read_csv('stocks_input.csv')

# Create a new DataFrame to store the output
output_df = pd.DataFrame()

# Iterate over the rows in the input DataFrame
for index, row in input_df.iterrows():
    # Extract the current row's symbols, dates, and prices
    current_row = {
        'symbol': row['symbol'],
        'date': row['date'],
        'price': row['price']
    }
    
    # Calculate the percentage change for the current row
    pct_change = ((row['price'] / row['price'].shift(1)) - 1).fillna(0)
    
    # Append the calculated percentage change to the output DataFrame
    output_df = output_df.append(current_row, ignore_index=True)

# Save the output DataFrame to a new CSV file
output_df.to_csv('stocks_pct.csv', index=False)
import pandas as pd

# Load the input CSV file into a DataFrame
input_df = pd.read_csv('stocks_input.csv')

# Create a new DataFrame with the same structure but with the output values
output_df = pd.DataFrame({
    'symbol': input_df['symbol'],
    'date': input_df['date'],
    'price': input_df['price'],
    'pct_change': input_df['pct_change'].values
})

# Save the output DataFrame to a new CSV file
output_df.to_csv('stocks_output.csv', index=False)
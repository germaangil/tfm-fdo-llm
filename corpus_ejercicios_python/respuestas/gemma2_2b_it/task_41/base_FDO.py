import pandas as pd

# Read the input CSV file
df = pd.read_csv("stocks_input.csv")

# Calculate the percentage change
df['pct_change'] = (df['price'] - df['price'].shift(1)) / df['price'].shift(1)

# Save the output CSV file
df.to_csv("stocks_pct.csv", index=False)
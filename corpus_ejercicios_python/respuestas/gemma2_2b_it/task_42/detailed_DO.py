import pandas as pd

# Read input data
df = pd.read_csv("seattle_fill_input.csv")

# Fill missing values
df.fillna(method='ffill', inplace=True)

# Write output data
df.to_csv("seattle_filled.csv", index=False)
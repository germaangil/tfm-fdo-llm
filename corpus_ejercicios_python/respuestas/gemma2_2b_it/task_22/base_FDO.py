import pandas as pd

# Read the input CSV file
df = pd.read_csv("airpassengers_input.csv")

# Pivot the DataFrame to create the wide table
df_wide = df.pivot(index='year', columns='month', values='passengers')

# Save the output CSV file
df_wide.to_csv("airpassengers_wide.csv", index=False)
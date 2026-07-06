import pandas as pd

# Read the input CSV file
df = pd.read_csv("tips_qcut_input.csv")

# Calculate the quartiles
df["bill_quartile"] = pd.qcut(df["total_bill"], q=4, labels=["Q1", "Q2", "Q3", "Q4"])

# Save the output CSV file
df.to_csv("tips_quartiles.csv", index=False)
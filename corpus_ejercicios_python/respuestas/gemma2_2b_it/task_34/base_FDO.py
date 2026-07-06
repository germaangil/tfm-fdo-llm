import pandas as pd

# Read the input CSV file
df = pd.read_csv("mpg_bin_input.csv")

# Define the bin edges and labels
bins = [0, 75, 150, 300]
labels = ['low', 'medium', 'high']

# Create the 'hp_category' column
df['hp_category'] = pd.cut(df['horsepower'], bins=bins, labels=labels, right=True)

# Save the output CSV file
df.to_csv("mpg_hp_bins.csv", index=False)
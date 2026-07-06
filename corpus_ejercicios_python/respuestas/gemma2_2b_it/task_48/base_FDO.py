import pandas as pd

# Read the input CSV file
df = pd.read_csv("seattle_center_input.csv")

# Calculate the mean 'temp_max' for each month
df['temp_centered'] = df['temp_max'] - df['temp_max'].groupby(df['date'].dt.month).transform('mean')

# Write the output CSV file
df.to_csv("seattle_centered.csv", index=False)
import pandas as pd

# Read the input CSV file
df = pd.read_csv("mpg_clean_input.csv")

# Drop rows with NaN values in 'horsepower'
df.dropna(subset=['horsepower'], inplace=True)

# Cast 'horsepower' to integer
df['horsepower'] = df['horsepower'].astype(int)

# Save the cleaned data to a new CSV file
df.to_csv("mpg_clean.csv", index=False)
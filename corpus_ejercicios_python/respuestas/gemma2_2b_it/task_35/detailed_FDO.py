import pandas as pd
import numpy as np

# Read the input data
df = pd.read_csv("mpg_clean_input.csv")

# Drop rows with missing 'horsepower' values
df.dropna(subset=['horsepower'], inplace=True)

# Cast 'horsepower' to integer
df['horsepower'] = df['horsepower'].astype(int)

# Save the cleaned data to the output file
df.to_csv("mpg_clean.csv", index=False)
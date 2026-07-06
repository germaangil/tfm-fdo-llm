import pandas as pd
import numpy as np

# Read the input data
df = pd.read_csv("penguins_input.csv")

# Drop rows with missing values
df_clean = df.dropna()

# Write the cleaned data to the output file
df_clean.to_csv("penguins_clean.csv", index=False)
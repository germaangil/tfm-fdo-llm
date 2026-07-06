import pandas as pd
import numpy as np

# Read input data
df = pd.read_csv("seattle_fill_input.csv")

# Fill missing values with forward fill
df['temp_max'] = df['temp_max'].ffill()

# Write output data
df.to_csv("seattle_filled.csv", index=False)
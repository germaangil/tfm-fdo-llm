import pandas as pd
import numpy as np

# Read input data
df = pd.read_csv("planets_filter_input.csv")

# Filter the data based on the 'method' column
df_filtered = df[df['method'] == 'Transit']

# Save the filtered data to the output file
df_filtered.to_csv("planets_transit.csv", index=False)
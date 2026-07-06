import pandas as pd
import numpy as np

# Read input data
df_celsius = pd.read_csv('temp_celsius_raw.csv')

# Convert to Fahrenheit
df_fahrenheit = df_celsius.apply(lambda row: (row['temperature'] * 9/5) + 32, axis=1)

# Write output data
df_fahrenheit.to_csv('temp_fahrenheit_real.csv', index=False)
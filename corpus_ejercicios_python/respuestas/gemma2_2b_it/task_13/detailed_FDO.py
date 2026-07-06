import pandas as pd
import numpy as np

# Read input data
df = pd.read_csv('temp_celsius_k_input.csv')

# Convert Celsius to Kelvin
df['temperature_k'] = df['temperature'] + 273.15

# Save output data
df.to_csv('temp_kelvin_output.csv', index=False)
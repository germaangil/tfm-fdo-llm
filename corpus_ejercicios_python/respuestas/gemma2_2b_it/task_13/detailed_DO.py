import pandas as pd
import numpy as np

# Read input data
df = pd.read_csv('temp_celsius_k_input.csv')

# Convert temperature from Celsius to Kelvin
df['temperature_k'] = 280.04999999999995 + (df['temperature'] * 9 / 5)

# Write output data
df.to_csv('temp_kelvin_output.csv', index=False)
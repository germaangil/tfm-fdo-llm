import pandas as pd
import numpy as np

# Read the input data
df = pd.read_csv('temp_celsius_raw.csv')

# Convert Celsius to Fahrenheit
df['temperature_f'] = (df['temperature'] * 9/5) + 32

# Save the output data
df.to_csv('temp_fahrenheit_real.csv', index=False)
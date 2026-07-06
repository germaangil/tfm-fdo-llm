import pandas as pd
import numpy as np

# Read input data
df = pd.read_csv('temp_mensual_input.csv')

# Calculate yearly mean temperature
df['year'] = pd.to_datetime(df['date']).dt.year
df['temperature_annual'] = df.groupby('year')['temperature'].transform('mean')

# Write output data
df.to_csv('temp_anual_real.csv', index=False)
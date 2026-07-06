import pandas as pd
import numpy as np

# Read input data
df = pd.read_csv('temp_diaria_real.csv')

# Calculate monthly average temperature
df['temperature'] = df.groupby(['date'])['temperature'].transform('mean')

# Write output data
df.to_csv('temp_mensual_real.csv', index=False)
import pandas as pd
import numpy as np

# Read input data
df = pd.read_csv('noaa_missing_telemetry.csv')

# Interpolate missing values
df['temperature_k'] = df['temperature_k'].interpolate(method='linear')

# Write output data
df.to_csv('noaa_interpolated_telemetry.csv', index=False)
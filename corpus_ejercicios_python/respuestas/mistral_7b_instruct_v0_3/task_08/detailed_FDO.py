import pandas as pd
from scipy.interpolate import interp1d

# Read input data
data = pd.read_csv('noaa_missing_telemetry.csv')

# Prepare data for interpolation
dates = pd.to_datetime(data['date'])
times = (dates - dates[0]) / pd.Timedelta('1 day')
data['time'] = times.values

# Interpolate missing values
f = interp1d(data['time'], data['temperature_k'])
data['temperature_k'] = f(times)

# Write output data
data.to_csv('noaa_interpolated_telemetry.csv', index=False)
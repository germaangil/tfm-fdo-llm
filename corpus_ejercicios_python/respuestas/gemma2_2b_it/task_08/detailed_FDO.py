import pandas as pd
import numpy as np

# Read input data
noaa_missing_telemetry = pd.read_csv("noaa_missing_telemetry.csv")

# Interpolate missing values
noaa_interpolated_telemetry = noaa_missing_telemetry.interpolate(method='linear')

# Write output data
noaa_interpolated_telemetry.to_csv("noaa_interpolated_telemetry.csv", index=False)
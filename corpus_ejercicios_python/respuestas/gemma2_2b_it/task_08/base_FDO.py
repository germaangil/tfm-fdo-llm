import pandas as pd

# Read the input file
df = pd.read_csv("noaa_missing_telemetry.csv")

# Interpolate the missing values
df["temperature_k"] = df["temperature_k"].interpolate(method="linear")

# Save the output file
df.to_csv("noaa_interpolated_telemetry.csv", index=False)
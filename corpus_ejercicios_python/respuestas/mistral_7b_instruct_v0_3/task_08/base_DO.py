import pandas as pd
from datetime import datetime
from math import (floor, ceil)

# Read the input CSV file
input_file = 'noaa_missing_telemetry.csv'
data = pd.read_csv(input_file)

# Extract the date and temperature columns
date = data['date']
temperature = data['temperature_k']

# Convert the date column to datetime objects
date = pd.to_datetime(date)

# Initialize an empty list to store the interpolated temperatures
interpolated_temperatures = []

# Iterate through the dates and interpolate the missing values
for i in range(len(date)):
    if pd.isna(temperature[i]):
        # Find the nearest non-missing values before and after the current date
        prev_index = date[i] - pd.Timedelta(days=1)
        next_index = date[i] + pd.Timedelta(days=1)

        # Find the indices of the previous and next non-missing values
        prev_index_val = date.searchsorted(prev_index)
        next_index_val = date.searchsorted(next_index)

        # Interpolate the temperature value
        if prev_index_val < next_index_val:
            # Linear interpolation
            prev_temp = temperature[prev_index_val]
            next_temp = temperature[next_index_val]
            interpolated_temp = prev_temp + ((next_temp - prev_temp) * ((date[i] - date[prev_index_val]).days + 1)) / (next_index_val - prev_index_val)
        else:
            # Extrapolation is not supported in this script
            interpolated_temp = None

        # Store the interpolated temperature
        interpolated_temperatures.append(interpolated_temp)
    else:
        interpolated_temperatures.append(temperature[i])

# Create a DataFrame with the interpolated data
interpolated_data = pd.DataFrame({'date': date, 'temperature_k': interpolated_temperatures})

# Write the output CSV file
output_file = 'noaa_interpolated_telemetry.csv'
interpolated_data.to_csv(output_file, index=False)
import pandas as pd

# Read the input CSV file
df_raw = pd.read_csv("temp_celsius_raw.csv")

# Convert Celsius to Fahrenheit
df_raw['temperature_f'] = df_raw['temperature'] * 9/5 + 32

# Write the output CSV file
df_raw.to_csv("temp_fahrenheit_real.csv", index=False)
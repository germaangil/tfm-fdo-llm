import pandas as pd

# Read the input CSV file
df = pd.read_csv("temp_celsius_raw.csv")

# Convert Celsius to Fahrenheit
df["temperature_f"] = (df["temperature"] * 9/5) + 32

# Save the output CSV file
df.to_csv("temp_fahrenheit_real.csv", index=False)
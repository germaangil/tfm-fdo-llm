import pandas as pd

# Read the input CSV file
df = pd.read_csv("temp_celsius_k_input.csv")

# Convert Celsius to Kelvin
df["temperature_k"] = (df["temperature"] + 273.15).round(4)

# Save the output CSV file
df.to_csv("temp_kelvin_output.csv", index=False)
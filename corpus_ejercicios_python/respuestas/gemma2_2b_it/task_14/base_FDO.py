import pandas as pd

# Read the input data
df = pd.read_csv("temp_rolling_input.csv")

# Calculate the rolling mean
df["rolling_mean_7"] = df["temperature"].rolling(window=7).mean()

# Write the output data
df.to_csv("temp_rolling_output.csv", index=False)
import pandas as pd

# Read the input data
input_data = pd.read_csv("temp_rolling_input.csv")

# Calculate the rolling mean for each date
input_data["rolling_mean_7"] = input_data["temperature"].rolling(window=7).mean()

# Write the output data
output_data = input_data.copy()
output_data.to_csv("temp_rolling_output.csv", index=False)
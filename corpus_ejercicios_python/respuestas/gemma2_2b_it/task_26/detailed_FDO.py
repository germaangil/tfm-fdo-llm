import pandas as pd
import numpy as np

# Read the input data
input_df = pd.read_csv("linnerud_input.csv")

# Calculate the 'situps_per_pulse' column
input_df["situps_per_pulse"] = input_df["Situps"] / input_df["Pulse"]

# Write the output data
output_df = input_df.copy()
output_df.to_csv("linnerud_ratio.csv", index=False)
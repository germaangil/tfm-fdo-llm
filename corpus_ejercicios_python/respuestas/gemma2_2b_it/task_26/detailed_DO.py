import pandas as pd
import numpy as np

# Read the input data
input_data = pd.read_csv("linnerud_input.csv")

# Calculate the ratio of situps to pulse
input_data["situps_per_pulse"] = input_data["Situps"] / input_data["Pulse"]

# Write the output data
output_data = input_data.to_csv("linnerud_ratio.csv", index=False)
import pandas as pd

# Read the input data
input_df = pd.read_csv("temp_minmax_input.csv")

# Transform the data
output_df = input_df.assign(min=input_df["temperature"].min(), max=input_df["temperature"].max()).rename(columns={"temperature": "min", "temperature": "max"})

# Write the output data
output_df.to_csv("temp_minmax_output.csv", index=False)
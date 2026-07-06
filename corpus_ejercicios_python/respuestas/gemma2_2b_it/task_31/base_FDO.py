import pandas as pd

# Read the input data
input_df = pd.read_csv("tips_ratio_input.csv")

# Calculate the tip percentage
input_df["tip_pct"] = input_df["tip"] / input_df["total_bill"]

# Write the output data
output_df = input_df.copy()
output_df.to_csv("tips_pct.csv", index=False)
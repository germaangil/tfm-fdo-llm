import pandas as pd
import numpy as np

# Read input data
input_df = pd.read_csv("gdp_filter_input.csv")

# Filter and transform data
output_df = input_df.loc[input_df["country"].str.contains("Arab", case=False)]
output_df = output_df.sort_values(by=["country"])

# Write output data
output_df.to_csv("gdp_filter_output.csv", index=False)
import pandas as pd
import numpy as np

# Read the input data
input_df = pd.read_csv("mpg_onehot_input.csv")

# One-hot encode the 'origin' column
input_df = pd.get_dummies(input_df, columns=['origin'], prefix=['origin_'])

# Write the output data
output_df = input_df.copy()
output_df.to_csv("mpg_onehot.csv", index=False)
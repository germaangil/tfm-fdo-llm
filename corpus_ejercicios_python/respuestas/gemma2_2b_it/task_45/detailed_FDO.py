import pandas as pd
import numpy as np

# Read the input data
input_df = pd.read_csv("gapminder_input.csv")

# Calculate the log10 of the 'pop' column
input_df["log_pop"] = np.log10(input_df["pop"])

# Save the output data
output_df = input_df.copy()
output_df.to_csv("gapminder_logpop.csv", index=False)
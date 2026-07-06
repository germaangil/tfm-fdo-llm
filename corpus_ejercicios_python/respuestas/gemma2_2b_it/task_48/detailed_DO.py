import pandas as pd
import numpy as np

# Read input data
seattle_center_df = pd.read_csv("seattle_center_input.csv")

# Calculate the centered temperature
seattle_center_df["temp_centered"] = np.where(seattle_center_df["temp_max"] > 0, 
                                            seattle_center_df["temp_max"] - 1, 
                                            seattle_center_df["temp_max"] + 1)

# Write output data
seattle_centered_df = seattle_center_df.copy()
seattle_centered_df.to_csv("seattle_centered.csv", index=False)
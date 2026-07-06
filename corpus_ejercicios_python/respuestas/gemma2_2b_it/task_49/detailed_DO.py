import pandas as pd
import numpy as np

# Read input data
df = pd.read_csv("gdp_excel_input.csv")

# Write output data
df.to_excel("gdp_output.xlsx", index=False)
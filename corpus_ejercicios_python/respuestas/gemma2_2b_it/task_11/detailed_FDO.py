import pandas as pd
import numpy as np

# Read the input data
df = pd.read_csv("gdp_ranking_input.csv")

# Sort by GDP and select top 5
top_5 = df.sort_values(by='gdp_usd', ascending=False).head(5)

# Write the output data
top_5.to_csv("gdp_top5_output.csv", index=False)
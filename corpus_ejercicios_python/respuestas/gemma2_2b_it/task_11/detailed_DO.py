import pandas as pd
import numpy as np

# Read input data
gdp_ranking_df = pd.read_csv("gdp_ranking_input.csv")

# Sort by GDP and select top 5
gdp_ranking_df = gdp_ranking_df.sort_values(by='gdp_usd', ascending=False).head(5)

# Write output data
gdp_ranking_df.to_csv("gdp_top5_output.csv", index=False)
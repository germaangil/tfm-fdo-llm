import pandas as pd
import numpy as np

iowa_input = pd.read_csv("iowa_input.csv")
iowa_cumulative = iowa_input.copy()
iowa_cumulative['cumulative'] = iowa_cumulative['net_generation'].cumsum()
iowa_cumulative.to_csv("iowa_cumulative.csv", index=False)
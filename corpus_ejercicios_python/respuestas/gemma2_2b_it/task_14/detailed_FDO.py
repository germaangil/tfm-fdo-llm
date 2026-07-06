import pandas as pd
import numpy as np
from datetime import datetime

# Read input data
df = pd.read_csv('temp_rolling_input.csv')

# Calculate rolling mean
df['rolling_mean_7'] = df['temperature'].rolling(window=7).mean()

# Write output data
df.to_csv('temp_rolling_output.csv', index=False)
import pandas as pd
import numpy as np

# Read input data
df = pd.read_csv('tips_pivot_input.csv')

# Pivot the data
df_pivot = df.pivot(index='day', columns=['Dinner', 'Lunch'], values='total_bill')

# Write output data
df_pivot.to_csv('tips_pivot.csv', index=False)
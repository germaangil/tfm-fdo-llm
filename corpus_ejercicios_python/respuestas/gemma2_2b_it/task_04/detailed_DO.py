import pandas as pd
import numpy as np

# Read input data
df_mensual = pd.read_csv('temp_mensual_input.csv')

# Calculate annual temperature
df_anual = df_mensual.groupby('year')['temperature'].mean()

# Write output data
df_anual.to_csv('temp_anual_real.csv', index=False)
import pandas as pd
import numpy as np

# Read input data
df = pd.read_csv('temp_diaria_real.csv')

# Calculate monthly averages
df['date'] = pd.to_datetime(df['date'])
df['month'] = df['date'].dt.strftime('%Y-%m')
df['monthly_average'] = df.groupby(['month'])['temperature'].transform('mean')

# Write output data
df.to_csv('temp_mensual_real.csv', index=False)
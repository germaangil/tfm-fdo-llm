import pandas as pd
import numpy as np

# Read input data
df = pd.read_csv('temp_dates_input.csv')

# Extract year, month, and day from the 'date' column
df['year'] = pd.to_datetime(df['date']).dt.year
df['month'] = pd.to_datetime(df['date']).dt.month
df['day'] = pd.to_datetime(df['date']).dt.day

# Rename the 'date' column to 'date'
df.rename(columns={'date': 'date'}, inplace=True)

# Write output data
df.to_csv('temp_dates_features.csv', index=False)
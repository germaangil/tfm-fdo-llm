import pandas as pd
from datetime import datetime

# Read input data
data = pd.read_csv('temp_mensual_input.csv', parse_dates=['date'], index_col='date')

# Calculate yearly mean temperature
data['year'] = data.index.year
result = data.groupby('year').mean()

# Write output data
result.to_csv('temp_anual_real.csv', index=False)
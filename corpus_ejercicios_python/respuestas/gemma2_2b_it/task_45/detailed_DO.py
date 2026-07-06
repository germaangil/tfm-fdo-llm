import pandas as pd
import numpy as np

# Read input data
df = pd.read_csv('gapminder_input.csv')

# Calculate log population
df['log_pop'] = np.log10(df['pop'])

# Write output data
df.to_csv('gapminder_logpop.csv', index=False)
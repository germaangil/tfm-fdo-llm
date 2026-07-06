import pandas as pd

# Read input data
input_data = pd.read_csv('titanic_rate_input.csv')

# Perform groupby and calculate mean
grouped_data = input_data.groupby('sex')['survived'].mean()

# Write output data
grouped_data.to_csv('titanic_surv_by_sex.csv', index=False)
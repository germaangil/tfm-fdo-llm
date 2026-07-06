import pandas as pd

# Load the input data
input_data = pd.read_csv('titanic_rate_input.csv')

# Write the output to a new CSV file with the same structure
output_data = input_data.groupby(['sex']).sum().reset_index()
output_data.to_csv('titanic_surv_by_sex.csv', index=False)
import pandas as pd

# Read the input data from the CSV file
input_data = pd.read_csv('gapminder_input.csv')

# Transform the 'pop' column to the base-10 logarithm (log10) using the 'log_pop' column
output_data = input_data.assign(log_pop=lambda df: df['pop'].apply(lambda x: math.log10(x)))

# Write the transformed data back to the CSV file
output_data.to_csv('gapminder_logpop.csv', index=False)
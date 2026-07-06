import pandas as pd

# Read input data
input_data = pd.read_csv('gapminder_input.csv', header=None, names=['country', 'year', 'pop'])

# Perform transformation
output_data = input_data.copy()
output_data['log_pop'] = output_data['pop'].apply(lambda x: np.log10(x))

# Write output data
output_data.to_csv('gapminder_logpop.csv', index=False)
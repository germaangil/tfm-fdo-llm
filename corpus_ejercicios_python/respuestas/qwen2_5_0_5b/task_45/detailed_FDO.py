import pandas as pd

# Load the input data
input_data = pd.read_csv('gapminder_input.csv')

# Create the output data with the desired transformations
output_data = input_data.copy()
output_data['log_pop'] = pd.Series(output_data['pop'].apply(lambda x: np.log10(x)))

# Save the output data to a new CSV file
output_data.to_csv('gapminder_logpop.csv', index=False)
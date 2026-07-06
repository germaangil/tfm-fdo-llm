import pandas as pd

# Read the input data from the CSV file
input_data = pd.read_csv('mpg_onehot_input.csv')

# Transform the input data to the desired format
output_data = input_data.copy()
output_data['origin'] = output_data['origin'].map({'Europe': 0, 'Japan': 1, 'USA': 2})
output_data.drop(columns=['origin'], inplace=True)

# Write the transformed data back to the CSV file
output_data.to_csv('mpg_onehot_output.csv', index=False)
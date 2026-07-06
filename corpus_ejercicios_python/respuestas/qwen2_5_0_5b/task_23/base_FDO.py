import pandas as pd

# Load the input data from the CSV file
input_data = pd.read_csv('diabetes_input.csv')

# Perform min-max normalization on the 'target' column
normalized_data = input_data.copy()
normalized_data['target_minmax'] = (normalized_data['target'] - normalized_data['target'].min()) / (normalized_data['target'].max() - normalized_data['target'].min())

# Save the normalized data to the CSV file
normalized_data.to_csv('diabetes_norm.csv', index=False)
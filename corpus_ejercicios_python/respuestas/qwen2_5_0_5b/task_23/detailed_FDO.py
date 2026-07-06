import pandas as pd

# Load the input data
input_data = pd.read_csv('diabetes_input.csv')

# Perform min-max normalization on the 'target' column
normalized_data = input_data.copy()
normalized_data['target_minmax'] = (input_data['target'] - input_data['target'].min()) / (input_data['target'].max() - input_data['target'].min())

# Save the normalized data to a new CSV file
output_data = normalized_data[['age', 'bmi', 'bp', 'target', 'target_minmax']]
output_data.to_csv('diabetes_norm.csv', index=False)

print("Normalization completed successfully.")
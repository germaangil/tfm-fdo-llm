import pandas as pd
from sklearn.preprocessing import MinMaxScaler

# Read input data
input_data = pd.read_csv('diabetes_input.csv')

# Normalize the target column
scaler = MinMaxScaler()
input_data['target'] = scaler.fit_transform(input_data[['target']])

# Add a new column with normalized target values
input_data['target_minmax'] = scaler.transform(input_data[['target']])

# Write output data
output_data = input_data[['age', 'bmi', 'bp', 'target', 'target_minmax']]
output_data.to_csv('diabetes_norm.csv', index=False)
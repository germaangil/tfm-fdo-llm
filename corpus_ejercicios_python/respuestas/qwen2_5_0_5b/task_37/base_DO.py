import pandas as pd

# Read the input data from the first file
input_data = pd.read_csv('titanic_rate_input.csv')

# Write the transformed data to the second file
output_data = input_data[['sex', 'survived']].copy()
output_data['sex'] = output_data['sex'].map({'male': 1, 'female': 0})
output_data['survived'] = output_data['survived'].map({'1': 1, '0': 0})

# Save the output data back to the CSV file
output_data.to_csv('titanic_surv_by_sex.csv', index=False)
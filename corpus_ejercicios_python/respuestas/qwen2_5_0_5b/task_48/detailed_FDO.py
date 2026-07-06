import pandas as pd

# Load the input data
input_data = pd.read_csv('seattle_center_input.csv')

# Perform the required transformations
transformed_data = input_data.groupby('date').apply(lambda x: x['temp_max'] - x['temp_max'].mean()).reset_index(name='temp_centered')

# Save the transformed data to a new CSV file
output_data = transformed_data.to_csv('seattle_centered.csv', index=False)

print("Output saved successfully.")
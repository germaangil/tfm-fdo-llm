import pandas as pd

# Load the input data
input_data = pd.read_csv('iris_melt_input.csv')

# Create the expected output data
output_data = pd.DataFrame({
    'species': input_data['species'],
    'measurement': input_data['measurement'],
    'value': input_data['value']
})

# Save the output data to a new CSV file
output_data.to_csv('iris_long.csv', index=False)

print("Output data saved successfully.")
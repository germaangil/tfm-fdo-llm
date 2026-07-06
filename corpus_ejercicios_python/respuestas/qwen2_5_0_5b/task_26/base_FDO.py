import pandas as pd

# Read the input data from the CSV file
input_data = pd.read_csv('linnerud_input.csv')

# Define the transformation function
def transform(dataframe):
    dataframe['situps_per_pulse'] = dataframe['Situps'] / dataframe['Pulse']
    return dataframe

# Apply the transformation to the input DataFrame
transformed_data = transform(input_data)

# Write the transformed data back to the CSV file
output_data = transformed_data.to_csv('linnerud_ratio.csv', index=False)
print(output_data)
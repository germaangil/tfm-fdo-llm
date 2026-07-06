import pandas as pd

# Load the input data
input_data = pd.read_csv('iris_filter_input.csv')

# Filter the data based on the 'species' column equal to 'setosa'
filtered_data = input_data[input_data['species'] == 'setosa']

# Save the filtered data to a new CSV file
filtered_data.to_csv('iris_setosa.csv', index=False)

print("Output file saved successfully.")
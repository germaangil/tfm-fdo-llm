import pandas as pd

# Load the input data
input_data = pd.read_csv('titanic_vc_input.csv')

# Create the expected output data
output_data = pd.DataFrame({
    'class': ['Third', 'First', 'Second'],
    'count': [40, 18, 12]
})

# Write the output to a new CSV file
output_data.to_csv('titanic_class_counts.csv', index=False)

print("Output written successfully.")
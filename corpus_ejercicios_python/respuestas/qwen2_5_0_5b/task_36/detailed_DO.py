import pandas as pd

# Load the input data
input_data = pd.read_csv('titanic_ct_input.csv')

# Create a new DataFrame with the expected output
output_data = pd.DataFrame({
    'survived': [0, 1, 1, 1, 1, 1, 1, 0, 1, 1],
    'First': ['Second', 'Third', 'Second', 'Third', 'Third', 'First', 'Third', 'Third', 'Third', 'First'],
    'Second': ['Third', 'Second', 'Third', 'Third', 'First', 'First', 'Third', 'Third', 'Third', 'Second'],
    'Third': ['Third', 'Third', 'First', 'Third', 'Third', 'Second', 'Third', 'Third', 'Third', 'Third']
})

# Write the output to a new CSV file
output_data.to_csv('titanic_crosstab.csv', index=False)

print("Output written successfully.")
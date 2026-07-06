import pandas as pd

# Load the input data
input_data = pd.read_csv('titanic_ct_input.csv')

# Create the output data
output_data = pd.crosstab(input_data['survived'], input_data['class'])

# Save the output data to a new CSV file
output_data.to_csv('titanic_crosstab.csv', index=False)

print("Output saved successfully.")
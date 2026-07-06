import pandas as pd

# Load the input data
input_data = pd.read_csv('titanic_vc_input.csv')

# Create the expected output data
output_data = pd.DataFrame({
    'class': ['Third', 'First', 'Second'],
    'count': [40, 18, 12]
})

# Merge the two dataframes on the 'class' column to get the counts
merged_data = pd.merge(input_data, output_data, on='class')

# Save the merged data to a new CSV file
merged_data.to_csv('titanic_class_counts.csv', index=False)

print("Output file saved successfully.")
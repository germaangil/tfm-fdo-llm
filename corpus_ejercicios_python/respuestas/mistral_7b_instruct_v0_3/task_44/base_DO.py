import pandas as pd

# Read the input file
input_data = pd.read_csv('titanic_vc_input.csv', header=None)

# Calculate the counts for each class
class_counts = input_data['class'].value_counts()

# Create a DataFrame with the class counts
output_data = pd.DataFrame({'class': class_counts.index, 'count': class_counts.values})

# Set the shape and columns of the output DataFrame
output_data.shape = (3, 2)
output_data.columns = ['class', 'count']

# Write the output DataFrame to a CSV file
output_data.to_csv('titanic_class_counts.csv', index=False)
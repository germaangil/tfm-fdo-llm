import pandas as pd

# Read the input data from the CSV file
input_data = pd.read_csv('titanic_vc_input.csv')

# Write the transformed data to the output CSV file
output_data = input_data[['class', 'count']].rename(columns={'class': 'class_count'})
output_data.to_csv('titanic_class_counts.csv', index=False)

print("Output written successfully.")
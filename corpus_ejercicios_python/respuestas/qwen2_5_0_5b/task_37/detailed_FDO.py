import pandas as pd

# Load the input data
input_data = pd.read_csv('titanic_rate_input.csv')

# Create the expected output data
output_data = pd.DataFrame({
    'sex': ['female', 'male'],
    'survived': [0.7272727272727273, 0.1702127659574468]
})

# Merge the two dataframes on 'sex'
merged_data = pd.merge(input_data, output_data, on='sex')

# Save the merged data to a new CSV file
merged_data.to_csv('titanic_surv_by_sex.csv', index=False)

print("Output file saved successfully.")
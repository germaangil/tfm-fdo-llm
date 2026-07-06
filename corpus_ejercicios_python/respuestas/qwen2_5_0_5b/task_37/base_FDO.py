import pandas as pd

# Load the input data from the CSV file
input_data = pd.read_csv('titanic_rate_input.csv')

# Perform the transformation to get the desired output
output_data = input_data.groupby(['sex'])['survived'].mean().reset_index()

# Save the transformed data back to the CSV file
output_data.to_csv('titanic_surv_by_sex.csv', index=False)

print("Output saved successfully.")
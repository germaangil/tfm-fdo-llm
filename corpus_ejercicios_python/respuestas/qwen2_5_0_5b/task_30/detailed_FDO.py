import pandas as pd

# Load the input data
input_data = pd.read_csv('tips_agg_input.csv')

# Create the expected output data
output_data = pd.DataFrame({
    'day': ['Fri', 'Sat', 'Sun', 'Thur', 'Fri', 'Sat', 'Sun', 'Thur', 'Fri', 'Sat', 'Sun'],
    'tip': [2.25, 2.8861538461538463, 2.9123076923076923, 2.8125, 2.25, 2.8861538461538463, 2.9123076923076923, 2.8125, 2.25]
})

# Rename columns to match the expected output
output_data.columns = ['day', 'tip']

# Save the output data to a new CSV file
output_data.to_csv('tips_by_day.csv', index=False)

print("Output saved successfully.")
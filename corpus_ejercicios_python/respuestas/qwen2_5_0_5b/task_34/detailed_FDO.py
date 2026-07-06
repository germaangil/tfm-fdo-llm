import pandas as pd

# Load the input data
input_data = pd.read_csv('mpg_bin_input.csv')

# Define the bins and labels
bins = [0, 75, 150, 300]
labels = ['low', 'medium', 'high']

# Create the output DataFrame
output_df = pd.DataFrame({
    'name': input_data['name'],
    'horsepower': input_data['horsepower'],
    'hp_category': pd.cut(input_data['horsepower'], bins=bins, labels=labels)
})

# Save the output to a new CSV file
output_df.to_csv('mpg_hp_bins.csv', index=False)
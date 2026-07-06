import pandas as pd

input_file = 'mpg_bin_input.csv'
output_file = 'mpg_hp_bins.csv'

# Read input data
data = pd.read_csv(input_file)

# Define horsepower categories
categories = {
    'low': (0, 100],
    'medium': (100, 200],
    'high': (200, float('inf'))
}

# Assign horsepower categories
data['hp_category'] = [categories[cat][0] <= x < categories[cat][1] for cat, x in zip(data['horsepower'], data['horsepower'])]

# Write output data
data.to_csv(output_file, index=False)
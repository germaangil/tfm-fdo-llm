import pandas as pd
import numpy as np

# Read input data
df_input = pd.read_csv('mpg_bin_input.csv')

# Define the horsepower bins
hp_bins = [0, 60, 80, 120, 150, 180]

# Create a new dataframe with the desired output
df_output = pd.DataFrame(columns=['name', 'horsepower', 'hp_category'])

# Assign the output values
for index, row in df_input.iterrows():
    name = row['name']
    horsepower = row['horsepower']
    if horsepower <= hp_bins[0]:
        hp_category = 'low'
    elif horsepower <= hp_bins[1]:
        hp_category = 'low'
    elif horsepower <= hp_bins[2]:
        hp_category = 'medium'
    elif horsepower <= hp_bins[3]:
        hp_category = 'medium'
    elif horsepower <= hp_bins[4]:
        hp_category = 'high'
    else:
        hp_category = 'high'

    df_output = df_output.append({'name': name, 'horsepower': horsepower, 'hp_category': hp_category}, ignore_index=True)

# Write the output to a CSV file
df_output.to_csv('mpg_hp_bins.csv', index=False)
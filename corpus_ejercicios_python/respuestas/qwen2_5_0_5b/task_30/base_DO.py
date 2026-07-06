import pandas as pd

def transform_data(input_file):
    # Read the input CSV file
    data = pd.read_csv(input_file)
    
    # Transform the data to create the desired output CSV file
    transformed_data = data.groupby('day').mean().reset_index()
    
    # Write the transformed data back to the output CSV file
    transformed_data.to_csv('tips_by_day.csv', index=False)

# Assuming the input file is named 'tips_agg_input.csv'
transform_data('tips_agg_input.csv')
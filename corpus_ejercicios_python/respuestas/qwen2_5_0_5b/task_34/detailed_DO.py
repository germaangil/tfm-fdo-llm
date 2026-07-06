import pandas as pd

# Input data files
input_files = ['mpg_bin_input.csv']

# Expected output data file
output_file = 'mpg_hp_bins.csv'

# Create a DataFrame to hold the transformed data
transformed_data = pd.DataFrame()

# Iterate over each input file and transform it into the expected output format
for filename in input_files:
    # Load the CSV file into a DataFrame
    df = pd.read_csv(filename)
    
    # Rename columns and add new columns with the desired structure
    df.columns = ['name', 'horsepower', 'hp_category']
    transformed_data = transformed_data.append(df)

# Save the transformed data back to a CSV file
transformed_data.to_csv(output_file, index=False)
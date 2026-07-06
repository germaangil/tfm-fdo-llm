import pandas as pd

# Input data files
input_files = ['mpg_clean_input.csv']

# Output data file
output_file = 'mpg_clean_output.csv'

# Create a DataFrame to hold the transformed data
transformed_data = pd.DataFrame()

# Iterate over each input file and transform it into the expected output format
for filename in input_files:
    # Load the CSV file into a DataFrame
    df = pd.read_csv(filename)
    
    # Rename columns if necessary
    df.columns = ['name', 'horsepower', 'mpg']
    
    # Drop rows with missing values
    df.dropna(inplace=True)
    
    # Convert horsepower and mpg to numeric types
    df['horsepower'] = df['horsepower'].astype(float)
    df['mpg'] = df['mpg'].astype(float)
    
    # Add the name column back to the DataFrame
    df.insert(0, 'name', df['name'])
    
    # Append the transformed DataFrame to the list of transformed DataFrames
    transformed_data = pd.concat([transformed_data, df], ignore_index=True)

# Save the transformed DataFrames to the output file
transformed_data.to_csv(output_file, index=False)
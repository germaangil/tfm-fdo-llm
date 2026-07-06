import pandas as pd

def transform_data(input_file):
    """
    Reads data from a CSV file and transforms it into the desired format.
    
    Parameters:
    - input_file: The path to the input CSV file
    
    Returns:
    A DataFrame containing transformed data with new column names.
    """
    # Read the input file
    df = pd.read_csv(input_file)
    
    # Define the new column names based on the original ones
    new_columns = ['date', 'temperature', 'year', 'month', 'day']
    
    # Create a DataFrame with the new column names
    transformed_df = pd.DataFrame(df.to_records(index=False),
                                  columns=new_columns)
    
    return transformed_df

# Example usage
input_file_path = "temp_dates_input.csv"
output_file_path = "temp_dates_features.csv"

transformed_data = transform_data(input_file_path)

# Save the transformed data to a new CSV file
transformed_data.to_csv(output_file_path, index=False)
print(f"Data has been successfully written to {output_file_path}")
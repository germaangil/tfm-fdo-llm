import pandas as pd

def transform_airpassengers(input_file):
    """
    Reads an input CSV file containing airline passenger data and transforms it.
    
    Args:
        input_file (str): The path to the input CSV file.
        
    Returns:
        pandas.DataFrame: A DataFrame with transformed data.
    """
    # Read the input file
    df = pd.read_csv(input_file)
    
    # Transform the data
    transformed_df = df.set_index('year').unstack(fill_value=0).fillna(0)
    
    # Write the transformed data back to a new CSV file
    transformed_df.to_csv('airpassengers_wide.csv', index=False)
    
    return transformed_df

# Example usage
transformed_data = transform_airpassengers('airpassengers_input.csv')
print(transformed_data)
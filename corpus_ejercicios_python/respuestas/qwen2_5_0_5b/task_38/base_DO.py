import pandas as pd

def transform_data(input_file):
    """
    Reads the input CSV file, transforms it to the desired format,
    and writes the transformed data to an output CSV file.
    
    :param input_file: The path to the input CSV file.
    :return: None
    """
    # Read the input CSV file
    df = pd.read_csv(input_file)
    
    # Transform the dataframe
    transformed_df = df.melt(id_vars='species', value_vars=['sepal_length', 'sepal_width', 'petal_length', 'petal_width'], var_name='measurement', value_name='value')
    
    # Write the transformed dataframe to an output CSV file
    transformed_df.to_csv('iris_long.csv', index=False)

# Example usage:
transform_data('/path/to/iris_melt_input.csv')
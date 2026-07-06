import pandas as pd

def transform_and_write(input_file_path, output_file_path):
    """
    Reads data from a CSV file, transforms it to one-hot encoding format,
    and writes the transformed data to another CSV file.
    
    :param input_file_path: Path to the input CSV file.
    :param output_file_path: Path to the output CSV file.
    """
    # Read the input CSV file
    df = pd.read_csv(input_file_path)
    
    # Transform the DataFrame to one-hot encoded format
    df_transformed = pd.get_dummies(df, columns=['origin'])
    
    # Write the transformed DataFrame to the output CSV file
    df_transformed.to_csv(output_file_path, index=False)

# Example usage:
transform_and_write('input_data/mpg_onehot_input.csv', 'output_data/mpg_onehot_output.csv')
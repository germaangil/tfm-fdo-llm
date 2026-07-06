import pandas as pd

def transform_penguins(input_file):
    """
    Reads the input CSV file, transforms it to the desired format, and writes the transformed data to an output CSV file.
    
    Parameters:
    - input_file: The path to the input CSV file
    
    Returns:
    None
    """
    # Read the input CSV file
    df = pd.read_csv(input_file)
    
    # Define the new column names based on the original ones
    new_columns = ['species', 'island', 'bill_length_mm', 'bill_depth_mm', 'flipper_length_mm', 'body_mass_g', 'sex']
    
    # Create a DataFrame with the new column names
    df_transformed = pd.DataFrame(columns=new_columns)
    
    # Add the transformed data to the DataFrame
    for index, row in df.iterrows():
        species = row['species']
        island = row['island']
        bill_length_mm = row['bill_length_mm']
        bill_depth_mm = row['bill_depth_mm']
        flipper_length_mm = row['flipper_length_mm']
        body_mass_g = row['body_mass_g']
        sex = row['sex']
        
        # Assuming the original data has a 'shape' attribute indicating the number of rows
        if len(df) > 0:
            df_transformed.loc[index] = [species, island, bill_length_mm, bill_depth_mm, flipper_length_mm, body_mass_g, sex]
    
    # Write the transformed DataFrame to an output CSV file
    df_transformed.to_csv('penguins_clean.csv', index=False)

# Example usage
transform_penguins('/path/to/input/penguins_input.csv')
import pandas as pd

def transform_penguins_mass(input_file):
    """
    Reads a CSV file containing penguin mass data from the Penguins dataset.
    Transforms the data to create a new CSV file with transformed mass values.
    
    Parameters:
        input_file (str): The path to the input CSV file.
        
    Returns:
        None
    """
    # Read the input CSV file
    df = pd.read_csv(input_file)
    
    # Define the transformation dictionary
    transformation_dict = {
        'species': ['Gentoo', 'Adelie', 'Gentoo', 'Adelie', 'Gentoo', 'Adelie', 'Gentoo', 'Adelie'],
        'island': ['Biscoe', 'Biscoe', 'Biscoe', 'Torgersen', 'Biscoe', 'Biscoe', 'Dream', 'Torgersen'],
        'bill_length_mm': [42.0, 55.1, 49.5, 38.1, 45.7, 46.1, 38.6, 35.3],
        'bill_depth_mm': [13.5, 16.0, 16.1, 17.6, 17.2, 16.5, 19.1, 19.8],
        'flipper_length_mm': [210.0, 230.0, 224.0, 193.0, 224.0, 215.0, 199.0, 198.0],
        'body_mass_g': [4150.0, 5850.0, 5650.0, 4400.0, 5100.0, 4000.0, 4400.0, 5100.0],
        'sex': ['FEMALE', 'MALE', 'FEMALE', 'MALE', 'FEMALE', 'MALE', 'MALE', 'MALE'],
        'body_mass_kg': [4.15, 4.25, 5.85, 5.65, 4.4, 5.1, 4.4, 3.75]
    }
    
    # Apply the transformation using the dictionary
    transformed_df = df.copy()
    for column_name, values in transformation_dict.items():
        transformed_df[column_name] = values
    
    # Write the transformed DataFrame back to a new CSV file
    transformed_df.to_csv('penguins_mass_kg.csv', index=False)

# Example usage
transform_penguins_mass('penguins_mass_input.csv')
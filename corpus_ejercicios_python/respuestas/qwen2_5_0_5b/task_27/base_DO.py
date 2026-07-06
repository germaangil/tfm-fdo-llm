import pandas as pd

def transform_planets(input_file):
    """
    Reads the input CSV file, transforms it to the desired format,
    and writes the transformed data to an output CSV file.
    
    :param input_file: The path to the input CSV file.
    :return: None
    """
    # Read the input CSV file
    df = pd.read_csv(input_file)
    
    # Define the new column names based on the transformation logic
    new_columns = ['method', 'number', 'orbital_period', 'mass', 'distance', 'year']
    
    # Create a DataFrame with the new column names
    df_transformed = pd.DataFrame(columns=new_columns)
    
    # Iterate over each row of the original DataFrame
    for index, row in df.iterrows():
        method, number, orbital_period, mass, distance, year = row['method'], row['number'], row['orbital_period'], row['mass'], row['distance'], row['year']
        
        # Apply the transformation logic to create the new column names
        if method == "Radial Velocity":
            new_method = f"{number} {orbital_period:.2f}"
        elif method == "Transit":
            new_method = f"{number} {distance:.2f}"
        else:
            raise ValueError("Unsupported method")
        
        # Append the transformed row to the new DataFrame
        df_transformed.loc[index] = [new_method, number, orbital_period, mass, distance, year]
    
    # Write the transformed DataFrame to the output CSV file
    df_transformed.to_csv('planets_clean_output.csv', index=False)

# Call the function with the provided input file name
transform_planets('input_data/planets_clean_input.csv')
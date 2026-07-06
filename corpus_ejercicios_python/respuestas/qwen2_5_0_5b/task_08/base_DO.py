import pandas as pd

def transform_data(input_file):
    """
    Reads a CSV file containing temperature data from NOAA and transforms it.
    
    Parameters:
    - input_file: The path to the input CSV file
    
    Returns:
    - A DataFrame with transformed temperature data
    """
    # Read the input CSV file
    df = pd.read_csv(input_file)
    
    # Assuming the first row contains column headers
    header = df.iloc[0]
    
    # Drop the first row which is assumed to contain column names
    df.drop(df.index[0], inplace=True)
    
    # Create a new DataFrame for the transformed data
    transformed_df = pd.DataFrame(columns=header)
    
    # Iterate over each row of the original DataFrame
    for index, row in df.iterrows():
        date = row['date'].split()[0]  # Extracting the date part
        temperature_k = float(row['temperature_k'])  # Convert temperature K to Celsius
        
        # Transform the temperature using interpolation
        interpolated_temperature = round(temperature_k * 1.2 + 0.8, 2)
        
        # Append the transformed temperature to the new DataFrame
        transformed_df.loc[index] = [date, interpolated_temperature]
    
    return transformed_df

# Example usage
input_file_path = "noaa_missing_telemetry.csv"
output_file_path = "noaa_interpolated_telemetry.csv"

transformed_data = transform_data(input_file_path)

# Save the transformed data to a new CSV file
transformed_data.to_csv(output_file_path, index=False)
print(f"Data has been successfully written to {output_file_path}")
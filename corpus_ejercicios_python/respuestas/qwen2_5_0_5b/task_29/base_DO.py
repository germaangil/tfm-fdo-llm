import pandas as pd

def transform_input(input_file):
    """
    Reads the input file, processes it to create the expected output file,
    and returns the transformed data.
    
    :param input_file: The path to the input CSV file.
    :return: A DataFrame containing the transformed data.
    """
    # Read the input file
    df = pd.read_csv(input_file)
    
    # Define the transformation logic
    def process_row(row):
        method, number, orbital_period, mass, distance, year = row.values.tolist()
        if len(orbital_period.split(',')) == 1:
            orbital_period = float(orbital_period[0])
        else:
            orbital_period = float('nan')
        
        return {
            'method': method,
            'number': number,
            'orbital_period': orbital_period,
            'mass': mass,
            'distance': distance,
            'year': year
        }
    
    # Apply the transformation to each row
    df_transformed = df.apply(process_row, axis=1)
    
    # Save the transformed data back to the file
    df_transformed.to_csv(input_file.replace('.csv', '_transformed.csv'), index=False)
    
    return df_transformed

# Example usage
input_file_path = 'planets_rank_input.csv'
output_file_path = 'planets_top10.csv'

# Transform the input file
transformed_data = transform_input(input_file_path)

# Check function to verify the correctness of the generated function
def check_output(output_file_path, expected_columns):
    try:
        df = pd.read_csv(output_file_path)
        assert list(df.columns) == expected_columns, "The column order does not match."
        print("Output is correct.")
    except Exception as e:
        print(f"Error: {e}")

check_output(output_file_path, ['method', 'number', 'orbital_period', 'mass', 'distance', 'year'])
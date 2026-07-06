import pandas as pd

def transform_wine_data(input_file):
    """
    Reads a CSV file containing wine data and transforms it into a new format.
    
    Parameters:
    - input_file: The path to the input CSV file
    
    Returns:
    A DataFrame with transformed data.
    """
    # Read the input CSV file
    df = pd.read_csv(input_file)
    
    # Transform the data
    df['feature'] = df.apply(lambda row: [row['alcohol'], row['malic_acid'], row['ash'], row['magnesium']], axis=1)
    
    return df

# Assuming the input file is named "wine_input.csv"
transformed_df = transform_wine_data('wine_input.csv')
print(transformed_df)
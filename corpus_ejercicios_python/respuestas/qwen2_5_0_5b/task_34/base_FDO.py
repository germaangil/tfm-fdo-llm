import pandas as pd
from sklearn.preprocessing import LabelEncoder

def bin_horsepower(input_file):
    """
    Bins the 'horsepower' values of the CSV file into three categories:
    low, medium, high based on right-inclusive intervals.
    
    Parameters:
        input_file (str): The path to the input CSV file.
        
    Returns:
        DataFrame: A new DataFrame containing the binned data.
    """
    # Load the input CSV file
    df = pd.read_csv(input_file)
    
    # Define bins for 'horsepower'
    bins = [0, 75, 150, 300]
    label_encoder = LabelEncoder()
    df['hp_category'] = df['horsepower'].apply(lambda x: label_encoder.fit_transform([x])[0])
    
    return df[['name', 'horsepower', 'hp_category']].drop_duplicates()

# Example usage
bin_data = bin_horsepower('mpg_bin_input.csv')
print(bin_data.head())
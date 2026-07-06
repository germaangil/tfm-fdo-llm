import pandas as pd

def transform_and_write(input_file_path, output_file_path):
    # Read the input CSV file
    df = pd.read_csv(input_file_path)

    # Transform the DataFrame to match the desired format
    transformed_df = df.copy()
    transformed_df['target'] = df['target'].apply(lambda x: round(x, 2))
    transformed_df['target_minmax'] = df['target'].apply(lambda x: round(x, 2))

    # Write the transformed DataFrame to the output CSV file
    transformed_df.to_csv(output_file_path, index=False)

# Example usage:
transform_and_write('diabetes_input.csv', 'diabetes_norm.csv')
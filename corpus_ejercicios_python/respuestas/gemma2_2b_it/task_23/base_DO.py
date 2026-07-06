import pandas as pd

def transform_data(input_file, output_file):
    df = pd.read_csv(input_file)
    df['target_minmax'] = df['target'].apply(lambda x: (x, x))
    df.to_csv(output_file, index=False)

if __name__ == "__main__":
    input_file = 'diabetes_input.csv'
    output_file = 'diabetes_norm.csv'
    transform_data(input_file, output_file)
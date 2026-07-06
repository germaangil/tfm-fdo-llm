import pandas as pd

# Read the input CSV file
input_file = 'tips_qcut_input.csv'
df_input = pd.read_csv(input_file)

# Define the transformation function to transform the data
def transform_data(df):
    # Calculate quartiles for total_bill, tip, and bill_quartile
    df['total_bill'] = df['total_bill'].quantile([0.25, 0.5, 0.75])
    df['tip'] = df['tip'].quantile([0.25, 0.5, 0.75])
    df['bill_quartile'] = df['bill_quartile'].quantile([0.25, 0.5, 0.75])

    return df

# Transform the DataFrame
transformed_df = transform_data(df_input)

# Write the transformed DataFrame to a new CSV file
output_file = 'tips_quartiles.csv'
transformed_df.to_csv(output_file, index=False)
print(f"Output saved to {output_file}")
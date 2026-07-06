import pandas as pd

# Read input data
input_file = 'tips_qcut_input.csv'
df = pd.read_csv(input_file)

# Transform data
df['bill_quartile'] = df['total_bill'].apply(lambda x: pd.qcut(df['total_bill'], q=4, labels=False).iloc[0])

# Write output data
output_file = 'tips_quartiles.csv'
df.to_csv(output_file, index=False)
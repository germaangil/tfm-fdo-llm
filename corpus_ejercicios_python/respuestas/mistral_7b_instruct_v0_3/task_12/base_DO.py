import pandas as pd

# Read the input CSV file
input_df = pd.read_csv('temp_dates_input.csv')

# Extract year, month, and day from the 'date' column
input_df['year'] = input_df['date'].apply(lambda x: x.year)
input_df['month'] = input_df['date'].apply(lambda x: x.month)
input_df['day'] = input_df['date'].apply(lambda x: x.day)

# Add the new columns to the DataFrame's 'columns' attribute
input_df.columns = ['date', 'temperature', 'year', 'month', 'day']

# Write the output CSV file
output_df = input_df.dropna()  # Drop any rows with missing data
output_df.to_csv('temp_dates_features.csv', index=False)
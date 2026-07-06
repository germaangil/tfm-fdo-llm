import pandas as pd

# Read the input CSV file
df = pd.read_csv("temp_dates_input.csv")

# Add the year, month, and day columns
df['year'] = df['date'].dt.year
df['month'] = df['date'].dt.month
df['day'] = df['date'].dt.day

# Save the transformed DataFrame to a new CSV file
df.to_csv("temp_dates_features.csv", index=False)
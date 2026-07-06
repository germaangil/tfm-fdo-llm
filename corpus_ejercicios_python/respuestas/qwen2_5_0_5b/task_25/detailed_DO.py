import pandas as pd

# Load the input CSV file into a DataFrame
wine_df = pd.read_csv('wine_input.csv')

# Save the DataFrame to a new CSV file with the same name but with .corr appended
wine_df.to_csv('wine_corr.csv', index=False, header=True, encoding='utf-8-sig')
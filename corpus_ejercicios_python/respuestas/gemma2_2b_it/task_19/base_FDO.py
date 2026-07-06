import pandas as pd

# Read the input CSV file
df = pd.read_csv("iris_filter_input.csv")

# Filter the dataframe to keep only rows where 'species' is 'setosa'
filtered_df = df[df['species'] == 'setosa']

# Save the filtered dataframe to a new CSV file
filtered_df.to_csv("iris_setosa.csv", index=False)
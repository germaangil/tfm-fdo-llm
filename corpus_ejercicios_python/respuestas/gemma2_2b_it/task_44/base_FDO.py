import pandas as pd

# Read the input CSV file
df = pd.read_csv("titanic_vc_input.csv")

# Count the occurrences of each class
class_counts = df['class'].value_counts()

# Create the output CSV file
df = pd.DataFrame({'class': class_counts.index, 'count': class_counts.values})
df.to_csv("titanic_class_counts.csv", index=False)
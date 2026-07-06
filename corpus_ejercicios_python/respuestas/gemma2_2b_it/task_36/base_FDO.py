import pandas as pd

# Read the input CSV file
df = pd.read_csv("titanic_ct_input.csv")

# Transform the data
df = df.reset_index()
df = df.rename(columns={"survived": "survived", "class": "class"})
df = df.pivot(index="survived", columns="class", values="class")

# Write the output CSV file
df.to_csv("titanic_crosstab.csv", index=False)
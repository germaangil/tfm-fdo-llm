import pandas as pd
import io

# Read input data
df = pd.read_csv("iris_filter_input.csv")

# Filter for 'setosa' species
filtered_df = df[df['species'] == 'setosa']

# Write output data
output_df = filtered_df.to_csv(index=False)
output_file = "iris_setosa.csv"
with open(output_file, "w") as f:
    f.write(output_df)
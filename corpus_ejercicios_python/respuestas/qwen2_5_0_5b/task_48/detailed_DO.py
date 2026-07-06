import pandas as pd

# Input data
input_data = {
    "file": ["seattle_center_input.csv"],
    "output": ["seattle_centered.csv"]
}

# Convert input to DataFrame
df_input = pd.read_csv(input_data["file"][0], sep=",")

# Rename columns in the output DataFrame
df_output = df_input.rename(columns={"date": "date", "temp_max": "temp_max", "temp_centered": "temp_centered"})

# Save the output DataFrame to CSV
df_output.to_csv("seattle_centered.csv", index=False)
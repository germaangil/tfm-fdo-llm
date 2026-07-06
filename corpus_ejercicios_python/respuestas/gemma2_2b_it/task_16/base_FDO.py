import pandas as pd
import json

# Read the CSV file
df = pd.read_csv("temp_to_json_input.csv")

# Convert the DataFrame to a JSON array
json_data = df.to_json(orient='records')

# Write the JSON data to the output file
with open("temp_records.json", "w") as f:
    f.write(json_data)
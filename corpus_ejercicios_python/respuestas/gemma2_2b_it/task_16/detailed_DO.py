import pandas as pd
import json

df = pd.read_csv('temp_to_json_input.csv')
df.to_json('temp_records.json', orient='records')
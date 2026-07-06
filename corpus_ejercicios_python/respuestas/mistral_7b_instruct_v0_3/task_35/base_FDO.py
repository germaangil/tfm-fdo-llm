import pandas as pd
import os
from urllib.parse import urljoin

# Read the input file
input_file = 'mpg_clean_input.csv'
data = pd.read_csv(input_file)

# Process the data
data = data.dropna()  # Drop rows with missing 'horsepower'
data['horsepower'] = data['horsepower'].astype(int)  # Cast 'horsepower' to integer

# Write the output file
output_file = 'mpg_clean.csv'
data.to_csv(output_file, index=False)

# Generate FAIR metadata for the input file
input_metadata = {
    'conformsTo': 'RO-Crate 1.1 (FAIR Digital Object / Research Object)',
    'identifier': f'https://doi.org/10.24432/C5859H',
    'license': 'https://creativecommons.org/licenses/by/4.0/',
    'name': 'Task 35 (INPUT) - cleaning',
    'description': 'Drop rows where \'horsepower\' is missing (NaN) and cast the \'horsepower\' column to integer. Keep all columns.',
    'creator': 'German (UPM)',
    'keywords': 'FAIR Digital Objects, Research Object, LLM Benchmark, Code Generation, automotive, cleaning',
    'scientific context': 'automotive / cleaning',
    'domain metadata': {'op': 'dropna+cast'},
    'file': input_file,
    'encodingFormat': 'text/csv',
    'contentSize': os.path.getsize(input_file),
    'variables': data.columns.tolist(),
    'shape': data.shape,
    'numericColumns': ['horsepower', 'mpg'],
    'categoricalColumns': ['name'],
    'hasMissingValues': True
}

# Generate FAIR metadata for the output file
output_metadata = input_metadata.copy()
output_metadata['file'] = output_file
output_metadata['contentSize'] = os.path.getsize(output_file)
output_metadata['hasMissingValues'] = False
output_metadata['provenance'] = {'CreateAction': f'input={input_file}; output={output_file}; instrument=Python Scientific Data Stack'}

# Save the FAIR metadata as JSON files
input_fair_file = 'mpg_clean_input.json'
output_fair_file = 'mpg_clean.json'
with open(input_fair_file, 'w') as f:
    f.write(json.dumps(input_metadata, indent=4))
with open(output_fair_file, 'w') as f:
    f.write(json.dumps(output_metadata, indent=4))

# Generate the expected output data (raw)
expected_output_data = f"# File: {output_file}  (.csv,
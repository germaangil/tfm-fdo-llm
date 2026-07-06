import pandas as pd
import os

# Read the input file
input_file = 'titanic_ct_input.csv'
data = pd.read_csv(input_file)

# Process the data
data = data.set_index('survived').reset_index(drop=True)
result = data.groupby(['class', 'survived']).size().unstack(fill_value=0)

# Write the output file
output_file = 'titanic_crosstab.csv'
result.to_csv(output_file, index=False)

# Generate FAIR metadata for input file
input_metadata = {
    'conformsTo': 'RO-Crate 1.1 (FAIR Digital Object / Research Object)',
    'identifier': 'https://www.encyclopedia-titanica.org/',
    'license': 'https://creativecommons.org/licenses/by/4.0/',
    'name': 'Task 36 (INPUT) - crosstab',
    'description': 'Build a cross-tabulation (counts) of \'survived\' (rows) by \'class\' (columns). Reset the index so \'survived\' is a column.',
    'creator': 'German (UPM)',
    'keywords': 'FAIR Digital Objects, Research Object, LLM Benchmark, Code Generation, demographics, crosstab',
    'scientific context': 'demographics / crosstab',
    'domain metadata': {'dataset': 'Titanic'},
    'file': {
        'encodingFormat': 'text/csv',
        'contentSize': str(os.path.getsize(input_file)),
        'variables': 'survived, class',
        'shape': f'{data.shape[0]} rows x {data.shape[1]} cols',
        'numericColumns': 'survived',
        'categoricalColumns': 'class',
        'hasMissingValues': 'False'
    }
}

# Generate FAIR metadata for output file
output_metadata = {
    'conformsTo': 'RO-Crate 1.1 (FAIR Digital Object / Research Object)',
    'identifier': 'https://www.encyclopedia-titanica.org/',
    'license': 'https://creativecommons.org/licenses/by/4.0/',
    'name': 'Task 36 (OUTPUT) - crosstab',
    'description': 'Build a cross-tabulation (counts) of \'survived\' (rows) by \'class\' (columns). Reset the index so \'survived\' is a column.',
    'creator': 'German (UPM)',
    'keywords': 'FAIR Digital Objects, Research Object, LLM Benchmark, Code Generation, demographics, crosstab',
    'scientific context': 'demographics / crosstab',
    'domain metadata': {'
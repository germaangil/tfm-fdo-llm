import pandas as pd

# Read input data
input_data = pd.read_csv('sunspots_input.csv', header=None, names=['YEAR', 'SUNACTIVITY'])

# Calculate year-over-year difference
input_data.insert(2, 'diff', input_data['SUNACTIVITY'].diff())

# Write output data
output_data = input_data.copy()
output_data.to_csv('sunspots_diff.csv', index=False)

# Define FAIR metadata for output data
output_metadata = {
    'conformsTo': 'RO-Crate 1.1 (FAIR Digital Object / Research Object)',
    'identifier': 'https://www.sidc.be/SILSO/',
    'license': 'https://creativecommons.org/licenses/by/4.0/',
    'name': 'Task 40 (OUTPUT) - diff',
    'description': 'Add a column \'diff\' with the year-over-year difference of \'SUNACTIVITY\'; the first value is NaN.',
    'creator': 'German (UPM)',
    'keywords': ['FAIR Digital Objects', 'Research Object', 'LLM Benchmark', 'Code Generation', 'solar_physics', 'diff'],
    'scientific context': 'solar_physics / diff',
    'domain metadata': {'dataset': 'Sunspots (SIDC)'},
    'file': {
        'encodingFormat': 'text/csv',
        'contentSize': str(output_data.size),
        'variables': output_data.columns.tolist(),
        'shape': str(output_data.shape),
        'numericColumns': output_data.select_dtypes(include=['number']).columns.tolist(),
        'hasMissingValues': str(output_data.isnull().values.any()).lower()
    },
    'provenance': {
        'CreateAction': f'input=sunspots_input.csv; output=sunspots_diff.csv; instrument=Python Scientific Data Stack'
    }
}
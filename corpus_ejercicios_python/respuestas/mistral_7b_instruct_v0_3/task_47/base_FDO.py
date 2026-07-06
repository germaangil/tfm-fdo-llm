import pandas as pd
from io import StringIO

# Read the input file
input_data = pd.read_csv(StringIO("""
shape=(40, 2), columns=['total_bill', 'tip']
total_bill,tip
26.88,3.12
13.0,2.0
31.27,5.0
16.82,4.0
14.52,2.0
9.55,1.45
19.77,2.0
14.0,3.0
15.01,2.09
20.08,3.15
32.4,6.0
9.68,1.32
25.56,4.34
22.23,5.0
19.81,4.19
"""))

# Transform the data
input_data['bill_quartile'] = pd.qcut(input_data['total_bill'], q=4, labels=['Q1', 'Q2', 'Q3', 'Q4'])

# Write the output file
output_data = input_data[['total_bill', 'tip', 'bill_quartile']]
output_data.to_csv('tips_quartiles.csv', index=False, header=True)

# Generate FAIR metadata for the input file
input_fdo = {
    "conformsTo": "RO-Crate 1.1 (FAIR Digital Object / Research Object)",
    "identifier": {"PID": "https://doi.org/10.1201/b19708"},
    "license": "https://creativecommons.org/licenses/by/4.0/",
    "name": "Task 47 (INPUT) - quantile_binning",
    "description": "Add a column 'bill_quartile' assigning each row to a quartile of 'total_bill' using pandas.qcut with q=4 and labels ['Q1','Q2','Q3','Q4'].",
    "creator": "German (UPM)",
    "keywords": ["FAIR Digital Objects", "Research Object", "LLM Benchmark", "Code Generation", "hospitality", "quantile_binning"],
    "scientific context": "hospitality / quantile_binning",
    "domain metadata": {"op": "qcut", "q": 4},
    "file": {
        "encodingFormat": "text/csv",
        "contentSize": 468,
        "variables": ["total_bill", "tip"],
        "shape": "40 rows x 2 cols",
        "numericColumns": ["total_bill", "tip"],
        "hasMissingValues": False
    }
}

# Generate FAIR metadata for the output file
output_fdo = {
    "con
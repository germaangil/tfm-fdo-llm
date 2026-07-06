import pandas as pd
import numpy as np
from datetime import datetime
from io import StringIO

# Read the input CSV file
input_df = pd.read_csv(open('seattle_center_input.csv', 'r'))

# Calculate the mean temperature for each month
month_means = input_df.groupby(input_df['date'].dt.month)['temp_max'].mean()

# Calculate the centered temperature for each data point
input_df['temp_centered'] = input_df['temp_max'] - month_means

# Write the output CSV file
output_df = input_df[['date', 'temp_max', 'temp_centered']]
output_df.to_csv('seattle_centered.csv', index=False, header=True)

# Generate FAIR metadata for the input file
input_fdo = {
    "conformsTo": "RO-Crate 1.1 (FAIR Digital Object / Research Object)",
    "identifier (PID)": "https://github.com/vega/vega-datasets",
    "license": "https://creativecommons.org/licenses/by/4.0/",
    "name": "Task 48 (INPUT) - groupby_transform",
    "description": "Add a column 'temp_centered' equal to 'temp_max' minus the mean 'temp_max' of its calendar month (group-mean centering by month of 'date').",
    "creator": "German (UPM)",
    "keywords": "FAIR Digital Objects, Research Object, LLM Benchmark, Code Generation, climatology, groupby_transform",
    "scientific context": "climatology / groupby_transform",
    "domain metadata": {"op": "group_center", "by": "month"},
    "file": "seattle_center_input.csv",
    "encodingFormat": "text/csv",
    "contentSize": len(open('seattle_center_input.csv', 'r').read()),
    "variables": "date, temp_max",
    "shape": str(input_df.shape),
    "numericColumns": "temp_max",
    "categoricalColumns": "date",
    "hasMissingValues": "False"
}

# Generate FAIR metadata for the output file
output_fdo = {
    "conformsTo": "RO-Crate 1.1 (FAIR Digital Object / Research Object)",
    "identifier (PID)": "https://github.com/vega/vega-datasets",
    "license": "https://creativecommons.org/licenses/by/4.0/",
    "name": "Task 48 (OUTPUT) - groupby_transform",
    "description": "Add a column 'temp_centered' equal to 'temp_max' minus the mean 'temp_max' of its calendar month (group-mean centering by month of 'date').",
    "creator": "German (UPM)",
    "keywords":
import csv
import numpy as np
import pandas as pd
from typing import Dict

def read_fdo(file_path: str) -> Dict:
    with open(file_path, 'r') as f:
        lines = [line for line in f]

    # Find the line with columns information
    columns_line_index = next((i for i, line in enumerate(lines) if line.startswith('columns=')), None)
    if columns_line_index is None:
        raise ValueError("Could not find the line with columns information")

    # Extract the columns information
    columns_line = lines[columns_line_index]
    columns = [column.strip() for column in columns_line.split(',')[1:]]

    # Find the line with shape information
    shape_line_index = next((i for i, line in enumerate(lines) if line.startswith('shape=')), None)
    if shape_line_index is None:
        raise ValueError("Could not find the line with shape information")

    # Extract the shape information
    shape_line = lines[shape_line_index]
    shape = tuple(map(int, shape_line.split(')')[0].split(', ')))

    # Extract the rest of the lines
    data = [row for row in lines[columns_line_index + 1: shape_line_index]]

    # Convert the data to a pandas DataFrame
    df = pd.DataFrame(data, columns=columns)

    # Extract the rest of the information from the lines
    metadata = {
        'conformsTo': 'RO-Crate 1.1 (FAIR Digital Object / Research Object)',
        'identifier (PID)': lines[0].strip(),
        'license': lines[1].strip(),
        'name': lines[2].strip(),
        'description': lines[3].strip(),
        'creator': lines[4].strip(),
        'keywords': lines[5].strip(),
        'scientific context': lines[6].strip(),
        'domain metadata': lines[7].strip(),
        'file': lines[8].strip(),
        'encodingFormat': lines[9].strip(),
        'contentSize': lines[10].strip(),
        'variables': ', '.join(columns),
        'shape': str(shape),
        'numericColumns': '',
        'categoricalColumns': ', '.join(columns),
        'hasMissingValues': 'False'
    }

    return metadata

def write_fdo(metadata: Dict, file_path: str):
    with open(file_path, 'w') as f:
        for line in metadata.values():
            f.write(f"{line}\n")

def filter_data(df: pd.DataFrame) -> pd.DataFrame:
    median = np.median(df['gdp_usd'])
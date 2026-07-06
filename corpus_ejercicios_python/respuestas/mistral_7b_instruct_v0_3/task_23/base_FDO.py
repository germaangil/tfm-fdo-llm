import csv
import numpy as np
from typing import List

def read_fdo(file_name: str) -> dict:
    with open(file_name, 'r') as f:
        lines = [line.strip() for line in f]

    # Extract FDO metadata
    metadata = {}
    for line in lines:
        if line.startswith('conformsTo:'):
            metadata['conformsTo'] = line.split(':')[1].strip()
        elif line.startswith('identifier (PID):'):
            metadata['identifier'] = line.split(':')[1].strip()
        elif line.startswith('license:'):
            metadata['license'] = line.split(':')[1].strip()
        elif line.startswith('name:'):
            metadata['name'] = line.split(':')[1].strip()
        elif line.startswith('description:'):
            metadata['description'] = line.split(':')[1].strip()
        elif line.startswith('creator:'):
            metadata['creator'] = line.split(':')[1].strip()
        elif line.startswith('keywords:'):
            metadata['keywords'] = line.split(':')[1].strip().split(', ')
        elif line.startswith('scientific context:'):
            metadata['scientific context'] = line.split(':')[1].strip()
        elif line.startswith('domain metadata:'):
            metadata['domain metadata'] = eval(line.split(':')[1].strip())
        elif line.startswith('file:'):
            metadata_file = {}
            for key, value in eval(line.split(':')[1].strip('{}').split(',')):
                metadata_file[key] = value.strip()
            metadata['metadata_file'] = metadata_file

    return metadata

def write_fdo(metadata: dict, file_name: str):
    with open(file_name, 'w') as f:
        for key, value in metadata.items():
            f.write(f'{key}:\n')
            if isinstance(value, dict):
                for sub_key, sub_value in value.items():
                    f.write(f'  {sub_key}:\n')
                    if isinstance(sub_value, str):
                        f.write(f'    {sub_value}\n')
                    elif isinstance(sub_value, list):
                        f.write('    [\n')
                        for item in sub_value:
                            f.write(f'      {item}\n')
                        f.write('    ]\n')
            elif isinstance(value, list):
                f.write('  [\n')
                for item in value:
                    f.write(f'    {item}\n')
                f.write('  ]\n')
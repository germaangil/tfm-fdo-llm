import csv
import os
from typing import Dict

def read_fdo(file_path: str) -> Dict:
    with open(file_path, 'r') as f:
        lines = [line.strip() for line in f]

    # Extract the FDO metadata from the file
    metadata = {}
    for line in lines:
        if line.startswith('conformsTo'):
            metadata['conformsTo'] = line.split(': ')[1]
        elif line.startswith('identifier (PID)'):
            metadata['identifier'] = line.split(': ')[1]
        elif line.startswith('license'):
            metadata['license'] = line.split(': ')[1]
        elif line.startswith('name'):
            metadata['name'] = line.split(': ')[1]
        elif line.startswith('description'):
            metadata['description'] = line.split(': ')[1]
        elif line.startswith('creator'):
            metadata['creator'] = line.split(': ')[1]
        elif line.startswith('keywords'):
            metadata['keywords'] = line.split(': ')[1]
        elif line.startswith('scientific context'):
            metadata['scientific context'] = line.split(': ')[1]
        elif line.startswith('domain metadata'):
            metadata['domain metadata'] = dict(map(lambda x: x.split(': '), lines[lines.index(line) + 1:]))
        elif line.startswith('file'):
            metadata['file'] = {}
            metadata['file']['encodingFormat'] = lines[lines.index(line) + 1].split(': ')[1]
            metadata['file']['contentSize'] = lines[lines.index(line) + 2].split(': ')[1]
            metadata['file']['variables'] = lines[lines.index(line) + 3].split(': ')[1].strip('[]').split(', ')
            metadata['file']['shape'] = lines[lines.index(line) + 4].split(': ')[1]
            metadata['file']['numericColumns'] = lines[lines.index(line) + 5].split(': ')[1].strip('[]').split(', ')
            metadata['file']['categoricalColumns'] = lines[lines.index(line) + 6].split(': ')[1].strip('[]').split(', ')
            metadata['file']['hasMissingValues'] = lines[lines.index(line) + 7].split(': ')[1]

    return metadata

def write_fdo(file_path: str, metadata: Dict):
    with open(file_path, 'w') as f:
        for key, value in metadata.items():
            f.write(f'{key}\n')
            if isinstance(value, dict):
                for sub_key,
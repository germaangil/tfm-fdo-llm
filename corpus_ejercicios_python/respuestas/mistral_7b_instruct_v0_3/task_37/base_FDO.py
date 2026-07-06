import csv
import os
from typing import Dict

def read_csv(file_path: str) -> list:
    with open(file_path, 'r') as csvfile:
        reader = csv.reader(csvfile)
        header = next(reader)
        data = [row for row in reader]
    return data

def process_data(data: list) -> Dict:
    sex_counts = {}
    survived_counts = {}
    for row in data:
        sex, survived = row
        sex_counts[sex] = sex_counts.get(sex, 0) + 1
        survived_counts[survived] = survived_counts.get(survived, 0) + 1

    total_rows = len(data)
    total_survived = sum(survived_counts.values())

    survival_rates = {
        'female': survived_counts.get('1', 0) / total_rows,
        'male': survived_counts.get('0', 0) / total_rows
    }

    return {
        'shape': (2, 2),
        'columns': ['sex', 'survived'],
        'data': [['female', survival_rates['female']], ['male', survival_rates['male']]]
    }

def write_csv(file_path: str, data: list):
    with open(file_path, 'w', newline='') as csvfile:
        writer = csv.writer(csvfile)
        writer.writerows(data)

def generate_fdo(file_name: str, data: list) -> Dict:
    return {
        'conformsTo': 'RO-Crate 1.1 (FAIR Digital Object / Research Object)',
        'identifier': f'https://www.encyclopedia-titanica.org/{file_name.replace(".csv", "")}',
        'license': 'https://creativecommons.org/licenses/by/4.0/',
        'name': f'Task 37 ({file_name[0:-4]} - groupby_rate)',
        'description': f'Group by \'{data[1][0][1]}\' and compute the mean of \'{data[1][1][1]}\' (the survival rate) per \'{data[1][0][1]}\'. Output columns: \'{data[1][0][1]\}', '\'{data[1][1][1]}\'.',
        'creator': 'German (UPM)',
        'keywords': f'FAIR Digital Objects, Research Object, LLM Benchmark, Code Generation, demographics, groupby_rate',
        'scientific context': 'demographics / groupby_rate',
        'domain metadata': {'metric': 'survival_rate'},
        'file': file_name,
        'encodingFormat': 'text/csv',
        'contentSize': len(data) * len(
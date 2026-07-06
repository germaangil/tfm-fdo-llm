import csv
from collections import defaultdict

# Define the horsepower categories
HP_CATEGORIES = {
    'low': (0, 100],
    'medium': [100, 200],
    'high': [200, float('inf')]
}

def get_hp_category(hp):
    for category, range_ in HP_CATEGORIES.items():
        if hp in range_:
            return category

def process_csv_file(file_name):
    with open(file_name, 'r') as csv_file:
        reader = csv.reader(csv_file)
        next(reader)  # Skip the header line
        data = []
        for row in reader:
            name, hp = row
            hp_category = get_hp_category(float(hp))
            data.append([name, hp, hp_category])
    return data

def write_output_csv(data, output_file_name):
    with open(output_file_name, 'w', newline='') as csv_file:
        fieldnames = ['name', 'horsepower', 'hp_category']
        writer = csv.writer(csv_file)
        writer.writerow(fieldnames)
        writer.writerows(data)

if __name__ == '__main__':
    input_files = ['mpg_bin_input.csv']
    for input_file in input_files:
        data = process_csv_file(input_file)
        output_file = f'mpg_hp_bins.csv'
        write_output_csv(data, output_file)
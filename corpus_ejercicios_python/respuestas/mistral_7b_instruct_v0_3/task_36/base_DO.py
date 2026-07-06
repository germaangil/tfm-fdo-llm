import csv
from collections import defaultdict

# Read the input CSV file
input_file = 'titanic_ct_input.csv'
data = []
with open(input_file, 'r') as f:
    reader = csv.reader(f)
    next(reader)  # Skip the header line
    data = list(reader)

# Process the data
counts = defaultdict(lambda: defaultdict(int))
for row in data:
    counts[row[0]][row[1]] += 1

# Write the output CSV file
output_file = 'titanic_crosstab.csv'
with open(output_file, 'w', newline='') as f:
    writer = csv.writer(f)
    writer.writerow(['survived'] + list(counts['1'].keys()) + list(counts['0'].keys()))
    for survived, count_dict in counts.items():
        row = [survived] + list(count_dict['1']) + list(count_dict['0'])
        writer.writerow(row)
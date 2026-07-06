import csv
import os
from collections import defaultdict
from operator import itemgetter

# Read all CSV files in the current directory
input_files = [f for f in os.listdir('.') if f.endswith('.csv')]

# Initialize a dictionary to store the data from each CSV file
data_dict = defaultdict(list)

# Read each CSV file and store the data in the dictionary
for file in input_files:
    with open(file, newline='') as csvfile:
        reader = csv.DictReader(csvfile)
        data_dict[file] = [row for row in reader]

# Combine all data into a single list
all_data = list(data_dict.values())

# Sort the data by the 'orbital_period' in ascending order
sorted_data = sorted(all_data, key=lambda x: x[0]['orbital_period'])

# Calculate the top 10 methods with the smallest orbital periods
top_10 = sorted_data[:10]

# Initialize the output CSV file
output_file = 'planets_top10.csv'
with open(output_file, 'w', newline='') as csvfile:
    fieldnames = ['method', 'number', 'orbital_period', 'mass', 'distance', 'year']
    writer = csv.DictWriter(csvfile, fieldnames=fieldnames)
    writer.writeheader()
    for row in top_10:
        writer.writerow(row[0])
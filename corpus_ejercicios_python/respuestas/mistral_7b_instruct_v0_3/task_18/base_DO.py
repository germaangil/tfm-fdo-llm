import csv
from collections import defaultdict

# Read the input file
input_file = 'iris_input.csv'
data = []
with open(input_file, 'r') as f:
    reader = csv.reader(f)
    header = next(reader)  # Skip the header line
    for row in reader:
        data.append(row)

# Process the data to calculate means for each species
species_data = defaultdict(list)
for row in data[1:]:
    species_data[row[-1]].append(row[:-1])

species_means = {}
for species, rows in species_data.items():
    n = len(rows)
    species_means[species] = [sum(map(float, col)) / n for col in zip(*rows)]

# Write the output file
output_file = 'iris_species_means.csv'
with open(output_file, 'w', newline='') as f:
    writer = csv.writer(f)
    writer.writerow(header[:-1] + [species])  # Add species column to the header
    writer.writerows(zip(*[['species'] + species_data[species] for species in species_means]))
    writer.writerow(header[:-1] + list(species_means.keys()) + [None])  # Write the means as rows
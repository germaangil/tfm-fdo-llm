import csv

input_file = "iris_filter_input.csv"
output_file = "iris_setosa.csv"

with open(input_file, 'r') as in_file, open(output_file, 'w', newline='') as out_file:
    reader = csv.reader(in_file)
    header = next(reader)  # Skip the header line
    data = []
    for row in reader:
        if row[-1] == 'setosa':
            data.append(row)

    writer = csv.writer(out_file)
    writer.writerow(header)
    writer.writerows(data)
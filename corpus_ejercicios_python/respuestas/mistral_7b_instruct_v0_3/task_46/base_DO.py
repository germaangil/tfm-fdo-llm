import csv

def one_hot_encode(column, categories):
    encoded = [0] * len(categories)
    encoded[categories.index(category)] = 1
    return encoded

def process_row(row, categories):
    return [row[0], row[1], *[one_hot_encode(row[2], categories)])

input_file = "mpg_onehot_input.csv"
output_file = "mpg_onehot.csv"

categories = set()

with open(input_file, "r") as input_file, open(output_file, "w", newline="") as output_file:
    csv_input = csv.reader(input_file)
    header = next(csv_input)
    categories.update(header[2].split(','))
    csv_input = (process_row(row, categories) for row in csv_input)

    csv_output = csv.writer(output_file)
    csv_output.writerow(header + [category for category in categories])
    csv_output.writerows(csv_input)
import csv

def process_csv(input_file, output_file):
    with open(input_file, 'r') as in_file, open(output_file, 'w', newline='') as out_file:
        reader = csv.reader(in_file)
        next(reader)  # Skip the header line
        data = []
        for row in reader:
            if len(row) == 3:  # Skip rows with empty values
                data.append(row)
            else:
                horsepower = int(row[1].replace('.', ''))  # Convert horsepower to integer and remove decimal point
                data.append([row[0], horsepower, row[2]])

        writer = csv.writer(out_file)
        writer.writerow(["name", "horsepower", "mpg"])
        writer.writerows(data)

# Call the function with the input and output file names
process_csv('mpg_clean_input.csv', 'mpg_clean.csv')
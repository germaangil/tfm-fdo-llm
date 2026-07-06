import csv

def convert_g_to_kg(value):
    return round(value / 1000, 3)

input_file = "penguins_mass_input.csv"
output_file = "penguins_mass_kg.csv"

with open(input_file, newline='') as csvfile, open(output_file, 'w', newline='') as output_csv:
    reader = csv.reader(csvfile)
    header = next(reader)  # Skip the header line
    shape = header[1:]  # Extract the shape of the data from the header
    columns = header[:1] + ['body_mass_g', 'sex'] + [f'body_mass_{unit}' for unit in shape]

    writer = csv.writer(output_csv)
    writer.writerow(columns)  # Write the modified header

    for row in reader:
        row[1] = row[6]  # Move the 'sex' column to the 'island' position
        row[6] = convert_g_to_kg(row[6])  # Convert the 'body_mass_g' to 'body_mass_kg'
        row.extend(row[7:])  # Move the rest of the columns to the right
        row[7:] = [round(value, 3) for value in row[7:]]  # Round the values to 3 decimal places
        writer.writerow(row)  # Write the modified row
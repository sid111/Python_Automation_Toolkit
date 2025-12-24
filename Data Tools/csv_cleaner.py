import csv

input_file = "input.csv"
output_file = "cleaned.csv"

with open(input_file, newline='') as infile, open(output_file, 'w', newline='') as outfile:
    reader = csv.reader(infile)
    writer = csv.writer(outfile)

    for row in reader:
        if any(cell.strip() for cell in row):
            writer.writerow(row)

print("CSV cleaned successfully.")

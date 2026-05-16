import csv

input_file = "people.csv"
male_file = "people_male.csv"
female_file = "people_female.csv"

with open(input_file, newline="") as infile, \
     open(male_file, "w", newline="") as mfile, \
     open(female_file, "w", newline="") as ffile:

    reader = csv.DictReader(infile)
    male_writer = csv.DictWriter(mfile, fieldnames=reader.fieldnames)
    female_writer = csv.DictWriter(ffile, fieldnames=reader.fieldnames)

    male_writer.writeheader()
    female_writer.writeheader()

    male_count = female_count = 0
    for row in reader:
        if row["Gender"] == "Male":
            male_writer.writerow(row)
            male_count += 1
        elif row["Gender"] == "Female":
            female_writer.writerow(row)
            female_count += 1

print(f"Done. {male_count} rows written to {male_file}, {female_count} rows written to {female_file}.")

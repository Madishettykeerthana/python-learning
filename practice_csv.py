import csv
with open("student.csv") as file :
    reader = csv.DictReader(file)

    for row in reader :
        print(f'{row["name"]} scored {row["marks"]} marks.')
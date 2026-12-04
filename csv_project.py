import csv
with open("student2.csv","w",newline="") as file:
    writer = csv.DictWriter(file,fieldnames=['name',"marks"])
    writer.writeheader()
    for i in range(6):
        name = input("Enter the name:")
        marks = int(input("Enter the marks:"))
        writer.writerow({"name": name, "marks": marks})
with open("student2.csv") as file:
    reader = csv.DictReader(file)
    for row in reader:
        print(f'{row["name"]} scored {row["marks"]} marks.')
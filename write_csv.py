import csv
with open("new_students.csv","w" , newline="") as file:
    writer = csv.DictWriter(file,fieldnames=["name","marks"])
    writer.writeheader()
    writer.writerow({"name": "Alice", "marks": 85})
    writer.writerow({"name": "Bob", "marks": 90})
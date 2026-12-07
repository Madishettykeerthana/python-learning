import json
name = input("enter your name:")
college = input("enter your college:")
branch = input("enter your branch:")
student = {
    "name" : name,
    "college" : college,
    "branch" : branch
}
with open("student.json","w") as file:
    json.dump(student,file)

with open("student.json") as file:
    student=json.load(file)
    print(student)
    print(student["name"])
    print(student["college"])
    print(student["branch"])
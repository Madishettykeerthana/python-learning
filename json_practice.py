import json
data= '{"name": "Keerthana", "college": "BVRIT", "branch": "CSE", "year": "2"}'
student = json.loads(data)

print(student["name"])
print(student["college"])
print(student["branch"])
print(student["year"])
"""
    7.Write a program to create a dictionary and 
    demonstrate dictionary methods and iteration. 
"""
student = {
    "name": "Komal",
    "age": 22,
    "course": "MCA"
}

print("Dictionary:", student)
print("Name:", student["name"])

student["city"] = "Rajkot"

print("Keys:", student.keys())
print("Values:", student.values())

for key, value in student.items():
    print(key, ":", value)

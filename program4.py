"""
    4.Write a program to demonstrate string 
    operations including slicing formatting and 
    built-in string functions. 
"""

s = "Python Programming"

print("String:", s)
print("Length:", len(s))
print("Uppercase:", s.upper())
print("Lowercase:", s.lower())
print("Replace:", s.replace("Python", "Java"))
print("Slice:", s[0:6])
print("Reverse:", s[::-1])

name = "Komal"
print("My name is {}".format(name))

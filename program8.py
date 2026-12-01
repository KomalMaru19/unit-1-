"""
    8.Write a program to explain mutable and 
    immutable objects in Python.
"""
# Mutable example
list1 = [10, 20, 30]
list1[0] = 100

print("Mutable List:", list1)

# Immutable example
t = (10, 20, 30)

print("Immutable Tuple:", t)

# Creating a new tuple
t = (100, 20, 30)

print("New Tuple:", t)

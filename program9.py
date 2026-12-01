"""
    9.Write a program to define and use user-defined 
    functions with different types of arguments.
"""    
def add(a, b):
    print("Addition:", a + b)

def greet(name="Komal"):
    print("Hello", name)

def student(name, age):
    print(name, age)

def total(*numbers):
    print("Sum:", sum(numbers))

add(10, 20)
greet()
student(age=22, name="Komal")
total(10, 20, 30, 40)

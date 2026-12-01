"""
    5.Write a program to create and manipulate lists 
    using indexing slicing and list comprehensions.
"""
numbers = [10, 20, 30, 40, 50]

print("Original List:", numbers)
print("First Element:", numbers[0])
print("Slicing:", numbers[1:4])

numbers.append(60)
numbers.remove(20)

print("Updated List:", numbers)

squares = [x*x for x in range(1, 6)]
print("Squares:", squares)

"""
    6.Write a program to illustrate the use of tuples 
    and sets with basic operations. 
"""
t = (10, 20, 30, 40)

print("Tuple:", t)
print("First Element:", t[0])
print("Length:", len(t))

s = {10, 20, 30, 20}

print("Set:", s)

s.add(40)
s.remove(10)

print("Updated Set:", s)

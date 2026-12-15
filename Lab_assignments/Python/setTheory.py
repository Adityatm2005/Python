# 4.Write a Python program to perform union, intersection, and difference operations on two sets

a = {1, 2, 3, 4, 5, 6} 
b = {4, 5, 6, 7, 8, 9}

print("Union of set a and b is : ", a | b)
print("Intersection of set a and b is : ", a & b)
print("Difference of set b in a and b is : ", a - b)
print("Difference of set a in a and b is : ", b - a)
print("Symmetric Difference of set a and b is : ", b ^ a)
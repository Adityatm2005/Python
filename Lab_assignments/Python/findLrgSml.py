# 2.Write a Python program to find the largest and smallest elements in a list.

a = [2,5,6,8,4,1,0,3,7,9,10]
largest = a[0]
smallest = a[0]
for i in range(len(a)):
    if largest <= a[i]:
        largest = a[i]
    if smallest >= a[i]:
        smallest = a[i]
           
print(f"Largest element in the list is: {largest}")
print(f"Smallest element in the list is: {smallest}")
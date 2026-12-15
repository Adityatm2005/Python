# 1.Write a Python program to find the second largest element in a given array (list) of integers.

a = [2,5,6,8,4,1,0,3,7,9,10]
largest = a[0]
slargest = a[0]
for i in range(len(a)):
    if largest < a[i]:
        slargest = largest
        largest = a[i]
    elif slargest < a[i] and slargest != largest:
        slargest = a[i]
           
print(f"Largest element in the list is: {largest}")
print(f"Largest element in the list is: {slargest}")

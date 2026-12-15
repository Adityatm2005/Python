# 3.Write a Python program to unpack tuple elements and calculate their average.
a = (70,80,60,75,85,90)
total = 0
count = len(a)

for i in range(count):
    total += a[i]

Avg = (total/count)

print("The Average of tuple a is : ",Avg)
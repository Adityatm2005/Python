# 5.Write a Python program to store student names and scores in a dictionary and find the topper.

students = {"Lucky": 88,"Tanvi": 92,"Aditya": 79,"Payal": 85,"Kashish": 95}
topper = {}
for i,(k,v) in enumerate(students.items()):
    if i < i+1:
        topper = {k:v}
print(f"The topper of class is {list(topper.keys())} with {list(topper.values())} marks")


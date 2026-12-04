#Question

'''Given a list of student marks, e.g., marks = [34, 78, 92, 45, 61, 29, 85],
write a Python program using built-in functions along with lambda
expressions to: Filter out passing marks (>= 40)'''

#Answer

marks = [34, 78, 92, 45, 61, 29, 85]

status = list(filter(lambda x: x >= 40, marks))
print("Pasing Marks: ", status)
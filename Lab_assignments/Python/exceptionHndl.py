# 6.Write a Python program demonstrating try, except, and finally blocks to handle an index error.

try:
    a = int(input("Enter first number: "))
    b = int(input("Enter second number: "))
    result = a/b
except ValueError:
    print("Error: Not a numeric value.")
except ZeroDivisionError:
    print("Division by zero is Undefined")
else:
    print("Result: ", result)
finally:
    print("Opration Ended")
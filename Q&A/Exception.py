#Question

'''Write a Python program that prompts the user for two numbers and an
arithmetic operator (+, -, *, /) and computes the result. Use try, except, else,
and finally blocks so the program does not crash on ValueError (non-
numeric input) or ZeroDivisionError (division by zero), prints the result
only when no exception occurs, and always prints a closing message in
finally.'''

#Answer

try:
    a = int(input("Enter first number: "))
    b = int(input("Enter second number: "))
    print("Addition : A\nSubtraction : S\nMultiplication : M\nDivision : D")
    operator = str(input("Enter an arithmetic operator: "))
    op = operator.upper().strip()
    if op == 'A':
        result = a + b
    elif op == 'S':
        result = a - b
    elif op == 'M':
        result = a * b
    elif op == 'D':
        result = a / b
    else:
        result = "Invalid operator"
    
except ValueError:
    print("Error: Not a numeric value.")
except ZeroDivisionError:
    print("Division by zero is Undefined")
else:
    print("Result: ", result)
finally:
    print("Opration Ended")
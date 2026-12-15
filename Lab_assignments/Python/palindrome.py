# 1.Write a Python program to reverse a string and check whether it is a palindrome.

a = "nun"

if a[::1] == a[::-1]:
    print(f"{a} is a pelindrome")
else:
    print("Not a pelindrome")
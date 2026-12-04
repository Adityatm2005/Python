#Question

'''Write the code for a user-defined module named string_tools.py containing
two functions: count_vowels(text) — returns the count of vowels (a, e, i,
o, u, case-insensitive) in text. is_palindrome(text) — returns True if text

(ignoring spaces and case) reads the same forward and backward, else
False.Then write a separate main.py script that imports count_vowels using
an alias (from string_tools import count_vowels as cv) and imports the
module itself (import string_tools) to call is_palindrome(), testing both
functions on sample strings.'''

#Answer

from pkg.string_tools import count_vowels as cv
from pkg import string_tools

a = "A man a plan a canal Panama"
b = "civic"
c = "hEllo"

print(a)
print("Vowels Count: ", cv(a))
print("Is Palindrome: ", string_tools.is_palindrome(a))
print("\n",b)
print("Vowels Count: ", cv(b))
print("Is Palindrome: ", string_tools.is_palindrome(b))
print("\n",c)
print("Vowels Count: ", cv(c))
print("Is Palindrome: ", string_tools.is_palindrome(c))
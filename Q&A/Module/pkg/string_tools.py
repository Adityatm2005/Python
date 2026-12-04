def count_vowels(text):
    vowels = 'aeiouAEIOU'
    count = 0
    for text in text:
        if text in vowels:
            count += 1
    return count

def is_palindrome(text):
    text = text.replace(" ", "").lower()
    Ans = text == text[::-1]
    return Ans
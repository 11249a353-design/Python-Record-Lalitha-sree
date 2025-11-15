# using_isdigit.py
text = input("Enter a string: ")

contains_digit = any(ch.isdigit() for ch in text)
print("Contains digit?", contains_digit)

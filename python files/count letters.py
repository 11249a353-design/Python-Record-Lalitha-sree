# count_chars_types.py
s = input("Enter a string: ")

letters = sum(ch.isalpha() for ch in s)
digits  = sum(ch.isdigit() for ch in s)
spaces  = sum(ch.isspace() for ch in s)
special = len(s) - letters - digits - spaces

print("Letters:", letters)
print("Digits :", digits)
print("Spaces :", spaces)
print("Special symbols:", special)

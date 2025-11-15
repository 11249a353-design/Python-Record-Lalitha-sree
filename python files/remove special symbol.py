# remove_punctuation.py
import string

s = input("Enter a string: ")
allowed = set(string.ascii_letters + string.digits + " ")
result = "".join(ch for ch in s if ch in allowed)
print("Cleaned string:", result)

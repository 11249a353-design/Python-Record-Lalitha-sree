# using_match.py
import re

text = input("Enter a string: ")

if re.match(r".*[0-9].*", text):
    print("Contains number? True")
else:
    print("Contains number? False")

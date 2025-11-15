# using_findall.py
import re

text = input("Enter a string: ")

numbers = re.findall(r"[0-9]", text)

print("Contains number?", len(numbers) > 0)
print("Numbers found:", numbers)

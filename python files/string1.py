# using_ord.py
text = input("Enter a string: ")

contains_number = False
for ch in text:
    if ord('0') <= ord(ch) <= ord('9'):
        contains_number = True
        break

print("Contains number?", contains_number)

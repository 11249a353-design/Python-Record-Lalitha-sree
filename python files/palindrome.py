from collections import Counter

value = input("Enter a value : ")

# Check palindrome
if value == value[::-1]:
    print("Palindrome")
else:
    print("Not Palindrome")

# Count occurrences of each digit/character
counted_dict = Counter(value)

for key in sorted(counted_dict.keys()):
    print(f'{key} appears {counted_dict[key]} times')

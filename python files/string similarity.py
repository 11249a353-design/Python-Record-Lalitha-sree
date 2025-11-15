from difflib import SequenceMatcher

s1 = input("Enter first string: ")
s2 = input("Enter second string: ")

similarity = SequenceMatcher(None, s1, s2).ratio()

print(f"String Similarity = {similarity:.2f}")

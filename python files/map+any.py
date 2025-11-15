# using_map_any.py
text = input("Enter a string: ")

contains_number = any(map(lambda ch: ch.isdigit(), text))
print("Contains number?", contains_number)

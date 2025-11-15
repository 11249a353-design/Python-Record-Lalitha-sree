# grams_to_kg.py
grams = int(input("Enter weight in grams: "))
kg = grams // 1000
remaining_grams = grams % 1000
print(f"{grams} grams = {kg} kilogram(s) and {remaining_grams} gram(s)")

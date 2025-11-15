# identity_checks.py
x1 = 5
y1 = 5
x2 = 'Hello'
y2 = 'Hello'
x3 = [1,2,3]
y3 = [1,2,3]

print("x1 is y1 ->", x1 is y1)
print("x2 is y2 ->", x2 is y2)
print("x3 is y3 ->", x3 is y3)

# Helpful note:
print("\nNote: 'is' checks identity (same object). For small ints and short strings Python may reuse objects (interning),\nso x1 is y1 and x2 is y2 may be True. Lists are distinct objects, so x3 is y3 is usually False.")

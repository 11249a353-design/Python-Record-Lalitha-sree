# string_demo.py
s = 'GoodMorning'
print("Full:", s)
print("s[0] =", s[0])
print("s[2] =", s[2])
print("last char:", s[len(s)-1])
print("length:", len(s))

print("negative indexing:", s[-1], s[-2])

s2 = 'Good Morning'
print("slice s[1:4]:", s2[1:4])
print("s[1:]:", s2[1:])
print("s[:4]:", s2[:4])
print("s[:]:", s2[:])
print("s[0:8:3]:", s2[0:8:3])
print("reverse:", s2[::-1])

# concatenation and multiplication
print("Concatenate:", "Good" + "-" + "Morning")
print("Multiply:", "Good" * 3)

# relational
print('"Hello" == "World"?', "Hello" == "World")
print('"Mumbai" > "Pune"?', "Mumbai" > "Pune")

# logical with strings
print('"Hello" and "World" ->', "Hello" and "World")
print('"" and "World" ->', "" and "World")
print('"" or "World" ->', "" or "World")
print('not "Hello" ->', not "Hello")
print('not "" ->', not "")

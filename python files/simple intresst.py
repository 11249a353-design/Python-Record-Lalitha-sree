# simple_interest.py
P = float(input("Enter principal (P): "))
T = float(input("Enter number of years (T): "))

if P > 100000:
    R = 5.0   # percent per annum
else:
    R = 3.5

SI = P * R * T / 100
print(f"Principal: {P}, Rate: {R}%, Years: {T}")
print(f"Simple Interest = {SI:.2f}")

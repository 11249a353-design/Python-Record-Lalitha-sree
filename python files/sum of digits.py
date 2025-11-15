# sum_of_digits.py
n = input("Enter an integer (can be negative): ").strip()
try:
    x = abs(int(n))
    s = 0
    while x > 0:
        s += x % 10
        x //= 10
    print("Sum of digits =", s)
except ValueError:
    print("Please enter a valid integer.")

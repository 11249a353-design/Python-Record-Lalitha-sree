# calculator.py
a = float(input("Enter first number: "))
op = input("Enter operator (+, -, *, /, //, %, **): ").strip()
b = float(input("Enter second number: "))

try:
    if op == "+":
        result = a + b
    elif op == "-":
        result = a - b
    elif op == "*":
        result = a * b
    elif op == "/":
        result = a / b
    elif op == "//":
        result = a // b
    elif op == "%":
        result = a % b
    elif op == "**":
        result = a ** b
    else:
        raise ValueError("Unknown operator")
    print("Result:", result)
except ZeroDivisionError:
    print("Error: Division by zero")
except Exception as e:
    print("Error:", e)

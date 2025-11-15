# program1.py
n = 10
try:
    res = n / 0
except ZeroDivisionError:
    print("Can't be divided by zero!")


# program2_syntax_demo.py
code = 'print("Hello world"'   # missing closing parenthesis => SyntaxError when compiled

try:
    compile(code, "<string>", "exec")
    exec(code)
except SyntaxError:
    print("Verify the try section is properly closed or not")



# program3.py
try:
    x = int("str")  # raises ValueError
    inv = 1 / x     # not reached if previous line raises
except ValueError:
    print("Not Valid! Give only integer input")
except ZeroDivisionError:
    print("Zero has no inverse!")


# program4a.py
try:
    n = 0
    res = 100 / n
except ZeroDivisionError:
    print("You can't divide by zero!")
    try:
        n = int(input('enter value: '))   # if user enters non-integer, inner except will catch it
        res = 100 / n
        print(res)
    except ValueError:
        print("Enter a valid number!")
    except ZeroDivisionError:
        print("Still dividing by zero is not allowed.")
else:
    print("Result is", res)
finally:
    print("Execution complete.")



# program5_1.py
a = ["10", "twenty", 30]  # mixed list

try:
    total = int(a[0]) + int(a[1])  # 'twenty' -> ValueError
    print(total)
except (ValueError, TypeError) as e:
    print("Error:", e)
except IndexError:
    print("Index out of range.")


# program5_1_alt.py
a = ["10", "twenty", 30]

try:
    total = int(a[0]) + int(a[1])
    print(total)
except TypeError:
    print("ERROR DUE TO type")
except ValueError:
    print("ERROR DUE TO value error")
except IndexError:
    print("Index out of range.")



# program6.py
try:
    numerator = int(input("Enter a numerator: "))
    denominator = int(input("Enter a denominator: "))
    result = numerator / denominator
except ValueError:
    print("Invalid input. Please enter an integer.")
except ZeroDivisionError:
    print("Error: Cannot divide by zero.")
except Exception as e:
    print(f"An unexpected error occurred: {e}")
else:
    print(f"The result of the division is: {result}")
finally:
    print("Program execution completed.")



# program7.py
try:
    f = open("example.txt", "r")
except FileNotFoundError:
    print("File not found!")
else:
    # executed only if no exception
    with f:
        print(f.read())
finally:
    # if file wasn't opened, f may not exist — guard it
    try:
        f.close()
    except Exception:
        pass


# program7_clean.py
try:
    with open("example.txt", "r") as f:
        print(f.read())
except FileNotFoundError:
    print("File not found!")


# program8.py
def divide(x, y):
    try:
        result = x / y
    except ZeroDivisionError:
        print("division by zero!")
    except TypeError:
        print("Type error: please provide numbers")
    else:
        print("result is", result)
    finally:
        print("executing finally clause")

divide(12, 0)
divide("12", "2")   # will trigger TypeError in Python 3 because strings cannot be divided



# program10.py
def divide_num(num):
    f = None
    try:
        f = open("testfile.txt", "a")
        r = 10 / num
        f.write("Result 10/%d is %d\n" % (num, r))
    except ZeroDivisionError as error:
        print(error)
        print('Zero is not a valid argument here')
    except FileNotFoundError as error:
        print(error)
        print('Passed file does not exist')
    except Exception as e:
        print("Unexpected error:", e)
    finally:
        print('closing file')
        if f:
            f.close()

divide_num(0)










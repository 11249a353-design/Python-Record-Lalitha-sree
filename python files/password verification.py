# password_verification_original_logic.py
l, u, p, d = 0, 0, 0, 0
s = "R@m@_f0rtu9e$"   # change this value to test other passwords

if len(s) >= 8:
    for i in s:
        # counting lowercase alphabets 
        if i.islower():
            l += 1            

        # counting uppercase alphabets
        if i.isupper():
            u += 1            

        # counting digits
        if i.isdigit():
            d += 1            

        # counting the mentioned special characters
        if i == '@' or i == '$' or i == '_':
            p += 1           

    # same final check logic you used: all four categories present
    # and the sum of counted characters equals the total length (no other chars allowed)
    if (l >= 1 and u >= 1 and p >= 1 and d >= 1 and (l + p + u + d) == len(s)):
        print("Valid Password")
    else:
        if u == 0:
            print("upper_case is missing")
        elif l == 0:
            print("lower_case is missing")
        if d == 0:
            print("digit is missing")
        if p == 0:
            print("symbol is missing")

        print("Invalid Password")
else:
    print("Invalid Password")
    print("Reason: Password must be at least 8 characters long.")

# invoice.py
cost = 5000.00
cgst = cost * 9/100
sgst = cost * 9/100
total = cost + cgst + sgst

print("INVOICE")
print("Particulars             Amount")
print(f"Cost of Production     : {cost:.2f}")
print(f"Add: CGST @ 9%         : {cgst:.2f}")
print(f"Add: SGST @ 9%         : {sgst:.2f}")
print("-------------------------------")
print(f"Total Cost of Product  : {total:.2f}")

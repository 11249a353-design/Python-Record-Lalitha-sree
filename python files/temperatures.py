# temps_analysis.py
temps = []
print("Enter temperatures separated by spaces:")
temps = list(map(float, input().strip().split()))

n = len(temps)
if n == 0:
    print("No temperatures given.")
else:
    total = sum(temps)
    avg = total / n
    days_above = sum(1 for t in temps if t > avg)
    temp_diff = max(temps) - min(temps)

    print(f"Average Temperature = {avg:.4f}")
    print("Days Above Average =", days_above)
    print("Temp Difference =", temp_diff)

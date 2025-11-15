# sum_stars.py
nights = int(input("Nights: "))
counts = []
for i in range(nights):
    v = int(input(f"Stars counted night {i+1}: "))
    counts.append(v)

total = sum(counts)
print("Total stars counted:", total)

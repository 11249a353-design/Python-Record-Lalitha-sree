# hash_pattern.py
height = int(input("Height: "))
width = int(input("Width: "))

middle_row = (height // 2) + 1  # same rule used to match example
for r in range(1, height + 1):
    if r == middle_row:
        print('#' * (width * 2))
    else:
        print('#' * width)

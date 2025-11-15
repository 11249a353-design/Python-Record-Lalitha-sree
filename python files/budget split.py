# budget_split.py
total = float(input("Total budget: "))
m_ratio = float(input("Marketing Ratio: "))
d_ratio = float(input("Development Ratio: "))
o_ratio = float(input("Operations Ratio: "))

total_ratio = m_ratio + d_ratio + o_ratio
marketing = total * (m_ratio / total_ratio)
development = total * (d_ratio / total_ratio)
operations = total * (o_ratio / total_ratio)

print(f"Marketing budget: {marketing:.2f}")
print(f"Development budget: {development:.2f}")
print(f"Operations budget: {operations:.2f}")

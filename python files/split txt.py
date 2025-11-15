# word_frequencies.py
from collections import Counter

s = 'apple mango apple orange orange apple guava mango mango'
words = s.split()
freq = Counter(words)

for w, c in freq.items():
    print(f"Frequency of {w} is : {c}")

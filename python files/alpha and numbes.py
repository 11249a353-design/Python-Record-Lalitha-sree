# words_with_alpha_num.py
import re

text = input("Enter text: ")
words = re.findall(r"\S+", text)  # split by whitespace but keep punctuation attached
alpha_num_words = [w for w in words if re.search(r"[A-Za-z]", w) and re.search(r"\d", w)]
print("Words containing both letters and digits:", alpha_num_words)

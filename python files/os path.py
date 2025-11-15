import os.path
import sys

fname = input("Enter the filename : ")

# Check if file exists
if not os.path.isfile(fname):
    print("File", fname, "doesn't exist")
    sys.exit(0)

# Open the file
infile = open(fname, 'r')
lineList = infile.readlines()

lineCount = int(input("Enter the number of lines you want to display : "))

# Display required number of lines
for i in range(lineCount):
    print(i + 1, ":", lineList[i], end="")

# Count occurrences of a word
word = input("Enter a word : ")
cnt = 0
for line in lineList:
    cnt += line.count(word)

print("The word", word, "appears", cnt, "times in the file")

infile.close()


f = open("wel.txt", "r")
print(f.read(-1))# complete file contents will be displayed


f = open("wel.txt", "r")
print(f.readable())


f = open("Wel.txt", "r")
f.seek(2)
print(f.readline())


f = open("WeL.txt", "r")
print(f.seekable())


   
f = open("Wel.txt", "r")
print(f.tell())


f = open("wel.txt", "r")
print(f.readline())
print(f.tell())

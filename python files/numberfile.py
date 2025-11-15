def main():
    obj1 = open("WriteNumbers.txt", "w")
    for x in range(1, 21):
        obj1.write(str(x))  # Convert int → str inside write()
        obj1.write(" ")
    obj1.close()

main()

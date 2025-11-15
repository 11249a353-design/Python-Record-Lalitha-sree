file_object = open("my_data.txt", "a")

print("Enter lines to append to the file. Type 'exit' to stop.")

while True:
    line = input("Enter line to append: ")
    if line.lower() == 'exit':
        break
    file_object.write(line + "\n")

# Close the file.
file_object.close()

print("Data appended to 'my_data.txt' successfully.")

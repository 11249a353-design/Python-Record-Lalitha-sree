file_object = open("my_data.txt", "r")

print("Content of 'my_data.txt':")

# Read the entire content of the file.
file_content = file_object.read()
print(file_content)

# Close the file.
file_object.close()


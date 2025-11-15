import shelve

# Open a shelf file (it will be created if it doesn't exist)
# 'c' means create if not exists, open for read/write
shelf_file = shelve.open('mydata.db', flag='c')

# Store variables in the shelf like a dictionary
shelf_file['my_string'] = "Hello, Shelve!"
shelf_file['my_list'] = [10, 20, 30, 40]
shelf_file['my_number'] = 123

# Close to ensure data is written
shelf_file.close()

# Reopen shelf for reading
shelf_file = shelve.open('mydata.db', flag='r')  # 'r' -> read-only

# Retrieve variables
retrieved_string = shelf_file['my_string']
retrieved_list = shelf_file['my_list']
retrieved_number = shelf_file['my_number']

print(f"Retrieved string: {retrieved_string}")
print(f"Retrieved list: {retrieved_list}")
print(f"Retrieved number: {retrieved_number}")

# Close shelf
shelf_file.close()

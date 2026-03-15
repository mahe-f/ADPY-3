new_file = open('New_File1.txt', 'x')
new_file.close()

import os

print("Checking if New_File1 exists or not....")

if os.path.exists("New_File1.txt"):
    os.remove("New_File1.txt")
else:
    print("The file does not exist")
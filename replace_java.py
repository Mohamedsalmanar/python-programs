import os
print(os.getcwd())

with open("practice/practice.txt", "r") as f:
    old_data = f.read()

with open("practice/practice.txt", "w+") as f:
    new_data = old_data.replace("Java","py")
    f.write(new_data)

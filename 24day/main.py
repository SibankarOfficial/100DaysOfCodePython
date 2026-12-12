# file = open("my_file.txt")
# contents = file.read()
# print(contents)
# file.close()
# print(contents)

with open("my_file.txt", mode="a") as file:
    file.write("\n New line add by python")

filename = open("example.txt")
content = filename.read()
print(content)

with open("new.txt", mode="w") as f:
    f.write("\n append")

with open("example.txt", mode="r") as f:
    contents = f.read()

print(contents)

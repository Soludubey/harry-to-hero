with open("9chapter/old.txt","r") as f:
    content = f.read()


with open("9chapter/python.txt","w") as f:
    f.write(content)
    
with open("9chapter/this.txt") as f:
    content = f.read()


with open("9chapter/this_copy.txt","w") as f:
    f.write(content)

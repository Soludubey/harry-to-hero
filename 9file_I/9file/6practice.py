with open("9chapter/log.txt") as f:
    content = f.read()
    if("python " in content):
        print("yes it is present in data")
    else:
        print("not present in python")

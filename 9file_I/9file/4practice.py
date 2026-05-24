word = "donkey"

with open("9chapter/donkey.txt","r") as f:
    content = f.read()
newcontent = content.replace(word,"#####")

with open("9chapter/donkey.txt","w") as f:
    f.write(newcontent)
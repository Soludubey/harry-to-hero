words = ["donkey","guh","hagal","land"]

with open("9chapter/2donkey.txt","r") as f:
    content = f.read()

for word in words:
        content = content.replace(word, "#" * len(word))


with open("9chapter/2donkey.txt","w") as f:
    f.write(content)
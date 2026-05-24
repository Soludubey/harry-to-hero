letter = '''Dear <|NAME|>,
You are has been selected for the position of <|POSITION|>.
Please report to the office on <|DATE|>.
'''

print(letter.replace("<|NAME|>", "Solu").replace("<|POSITION|>", "Software Engineer").replace("<|DATE|>", "June 30,2028 "))


# this has use as replace techniques
# basically it is used to replace the string with the new string which we want to replace it with.
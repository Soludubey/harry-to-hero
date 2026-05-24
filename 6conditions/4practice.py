char = (input("Enter your char: "))

if(len(char) < 8 and len(char) > 0):
    print("That is in Range")
elif(len(char) == 8):
    print("That is in Range but it is the last number of the range")

else:
    print("that is out of range")

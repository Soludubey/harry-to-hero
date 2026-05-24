p1 = "buy now"
p2 = "limited offer"
p3 = "click here"
p4 = "you are interested call now"

message = input("Enter your Message: ")

if(p1,p2,p3,p4 in message):
    print("This is a Spam")
else:
    print("Not a Spam")
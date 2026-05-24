'''
1 for snake 
-1 for water
0 for gun
'''

computer = -1
youstr = input("Enter Your Choice: ")
youDict = {"s":1, "w":-1,"g":0}
you = youDict[youstr]


if(computer == you):
    print("it is draw")
else:    
    if(computer ==-1 and you ==1):
        print("you win!")

    elif(computer ==-1 and you ==0):
        print("you loss!")

    elif(computer ==1 and you ==-1):
        print("you loss!")

    elif(computer ==1 and you ==0):
        print("you win!")

    elif(computer ==0 and you ==-1):
        print("you win!")

    elif(computer ==0 and you ==1):
        print("you lose!")

    else:
        print("Something has worng here")    

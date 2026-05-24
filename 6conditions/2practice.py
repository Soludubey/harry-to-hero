marks1 = int(input("Enter your marks1: "))
marks2 = int(input("Enter your marks2: "))
marks3 = int(input("Enter your marks3: "))
marks4 = int(input("Enter your marks4: "))
marks5 = int(input("Enter your marks5: "))


marks_percantage = ((100)*(marks1 + marks2 + marks3 + marks4 + marks5))/500


if(marks_percantage >= 40):
    print("you had passed the exam")

else:
    print("You had failedd in the exam, So try next time ")


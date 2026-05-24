class Employee:
    company = "ITC"
    name = "default name"
    def show(self):
        print(f"The name is {self.name} and the salary is {self.company}")

class coder:
    language = "Python"
    def printlanguage(self):
        print(f"The Codder Language: {self.language}")        



class Programmer(Employee,coder):
    company = "ITC Infotech"
    language = "java"

def showlanguage(self):
    print(f"The name is {self.company} and he is good  {self.language}")
            
       
a = Employee()
b = Programmer()
b.printlanguage()

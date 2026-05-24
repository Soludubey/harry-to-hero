class Employee:
    company = "ITC"
    def show(self):
        print(f"The name is {self.name} and the salary is {self.salary}")

# class Programmer:
#     company = "Micro"
#     def show(self):
#         print(f"The name is {self.name} and the salary is {self.salary}")

#     def showlanguage(self):
#         def show(self):
#             print(f"The name is {self.name} and he is good  {self.language}")


class Programmer(Employee):
    company = "ITC Infotech"
def showlanguage(self):
    print(f"The name is {self.name} and he is good  {self.language}")
            
       
a = Employee()
b = Programmer()
print(a.company,b.company)
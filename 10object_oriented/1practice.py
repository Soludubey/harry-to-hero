class Programmer:
    company = "Microsoft"
    def __init__(self, name, salary, pincode):
        self.name = name
        self.salary = salary
        self.pincode = pincode


s = Programmer("SoluDubey" ,1000000, 841437)
print(s.name, s.salary, s.pincode, s.company)

h = Programmer("Harry" ,1000000, 841437)
print(h.name, h.salary, h.pincode, h.company)


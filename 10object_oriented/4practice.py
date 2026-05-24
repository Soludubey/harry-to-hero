class Calculator:
    def __init__(self, n):
        self.n = n

    def square(self):
        print(f"the square is {self.n*self.n}")
    def cube(self):
        print(f"the cube is {self.n*self.n*self.n}")    
@staticmethod
def hello():
    print("Hello namste")
a = hello()    
a = Calculator(4)
a.square()
a.cube()

from random import randint

class Train:
        
    def __init__(self,trainNo):
        self.trainNo = trainNo

    def book(self, fro, to):
        print(f"Ticket is booked in train no: {self.trainNo}\nfrom {fro} to {to}")

    def getStatus(self):
         print(f"train is now running on time, train no: {self.trainNo}")

    def getFare(self,fro,to):
         print(f"Ticket is booked in train no: {self.trainNo}from {fro} to {to}:{randint(1111,22220)}")

t = Train(12522)
t.book("rampur","delhi")
t.getStatus()
t.getFare("rampur","delhi")

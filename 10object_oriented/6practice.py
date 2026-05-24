from random import randint

class Train:
        
    def __init__(slf,trainNo):
        slf.trainNo = trainNo

    def book(slf, fro, to):
        print(f"Ticket is booked in train no: {slf.trainNo}\nfrom {fro} to {to}")

    def getStatus(slf):
         print(f"train is now running on time, train no: {slf.trainNo}")

    def getFare(slf,fro,to):
         print(f"Ticket is booked in train no: {slf.trainNo}from {fro} to {to}:{randint(1111,22220)}")

t = Train(12522)
t.book("rampur","delhi")
t.getStatus()
t.getFare("rampur","delhi")

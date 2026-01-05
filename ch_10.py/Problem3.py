from random import randint

class train:

    def __init__(self,trainNo):
        self.trainNo=trainNo

    def book(self, From ,TO):
        print(f"Your Ticket is booked for the train No- {self.trainNo} from {From} To {TO}")

    def status(self):
        print(f"Train No-{self.trainNo} is running on Time")

    def fair(self, From, To):
        print(f"The ticket Price for the train no-{self.trainNo} running From {From} To {To} is {randint(50, 500)} ")

        
        

r=train(4001)

r.book("Pune","Hyderabad")
r.status()
r.fair("Pune" ,"Hyderabad")


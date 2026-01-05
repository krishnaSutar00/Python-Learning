from random import randint

class train:

    def __init__(slf,trainNo):
        slf.trainNo=trainNo

    def book(slf, From ,TO):
        print(f"Your Ticket is booked for the train No- {slf.trainNo} from {From} To {TO}")

    def status(slf):
        print(f"Train No-{slf.trainNo} is running on Time")

    def fair(slf, From, To):
        print(f"The ticket Price for the train no-{slf.trainNo} running From {From} To {To} is {randint(50, 500)} ")

        
        

r=train(4001)

r.book("Pune","Hyderabad")
r.status()
r.fair("Pune" ,"Hyderabad")


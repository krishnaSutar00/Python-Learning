class employee:
    name="krishna"
    langauge= "Python"
    salary= 1500000

    def __init__(self):
        print("Object created!")#Dunder method 
        


    def getinfo(self):
        print(f"The Employee {self.name} who has salary {self.salary} and he works on language {self.langauge}")

    @staticmethod
    def greet():
        print("Good morning!")


krishna=employee()
krishna.langauge="C"
krishna.getinfo()
krishna.greet()

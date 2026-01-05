class employee:
    company= "Google"
    name="Krishna"
    salary=1500000
    def salaries(self):
        print(f"The salary of the employee is {self.salary}")


class coder:
    langauges="javascript"
    software="VScode"
    def Software(self):
        print(f"The software used is {self.software}")


class programmer(employee, coder):
    company= "Microsoft"
    def langauge(self):
       
        print(f"The name of the employee- {self.name} who is working on the langauge- {self.langauges} ")


a=employee()
b=programmer()



b.salaries()
b.Software()
b.langauge()
class employee:
    company= "Google"

    def salary(self):
        print(f"The salary of the employee is {self.salary}")


class programmer(employee):
    company= "Microsoft"
    def langauge(self):
        print(f"The name of the employee- {self.name} who is working on the langauge- {self.langauge} ")


a=employee()
b=programmer()

print(a.company,b.company)
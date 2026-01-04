class employee:
    name="krishna"
    langauge= "Python"
    salary= 1500000

    def getinfo(self):
        print(f"The Employee {self.name} which have salary of {self.salary} and he works on language {self.langauge}")

krishna=employee()
krishna.langauge="C"
krishna.getinfo()
# print(krishna.salary,krishna.langauge)


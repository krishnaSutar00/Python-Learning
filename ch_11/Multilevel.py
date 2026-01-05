class Company:
    Name="Google"
    CEO="S P"
    def Moto(self):
        print(f"The company {self.Name} whos CEO is {self.CEO}")



class Supervisor(Company):
    sector="Information Technology"
    Sname="D K"

    def Sinfo(self):
        print(f"Supervisor {self.Sname} who is in sector {self.sector} which comes under {self.Name}")

  


class Employee(Supervisor):
    Ename="MSD"
    Salary=150000

    def Einfo(self):
        print(f"The employee {self.Ename} who have salary of {self.Salary} who have supervisor {self.Sname}")
 


p=Employee()

p.Einfo()
p.Sinfo()
p.Moto( )
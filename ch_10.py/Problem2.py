class Calculator:

    def __init__(self,n):
        self.n=n

    def square(self):
        print(f"The square is {self.n*self.n}")
    def cube(self):
        print(f"The cube is {self.n*self.n*self.n}")
    def squareRoot(self):
        print(f"The squareRoot is {self.n**0.5}")


r=Calculator(16)

r.square()
r.cube()
r.squareRoot()

class employee:
    a=1

    def PR(self):
        print(f"The value of a is {self.a}")


class Second:
    a=1
    @classmethod
    def PR(cls):
        print(f"The value of a is {cls.a}")


e=employee()
S=Second()

e.a=45


S.a=45

    
e.PR()
S.PR()
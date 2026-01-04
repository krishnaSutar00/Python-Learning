age=int(input("Enter your age"))


if(age<=0):
    print("You are entering invalid age")

elif(age>60):
    print("You are too old ")
    
elif(age>=18 ):
    print("You are an adult")


else:
    print("You are below the age of 18")
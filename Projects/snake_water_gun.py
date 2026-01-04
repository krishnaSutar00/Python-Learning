import random
'''
water- -1
snake- 1
gun- 0
'''

computer=random.choice([-1 ,1 ,0])

youstr=input("Enter your choice: ")
youdict={"s":1 ,"w":-1 ,"g":0}
reversedict={1:"snake",-1:"water",0:"gun"}

you=youdict[youstr]

print(f"You choose {reversedict[you]} And Computer Choose {reversedict[computer]}")

if(you==computer):
    print("Its a draw")

else:

    if(you==1 and computer==-1):
        print("You win")

    elif(you==1 and computer==0):
        print("You loose")

    elif(you==-1 and computer==0):
        print("You Won")
    
    elif(you==-1 and computer==1):
        print("You loose")

    elif(you==0 and computer==1):
        print("You won")

    elif(you==0 and computer==-1):
        print("You loose")

    else:
        print("Something went wrong")
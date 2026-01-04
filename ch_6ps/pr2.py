p1="buy"
p2="purchase"
p3="color trading"
p4="telegram"

msg=input("Enter your message: ")


if((p1 in msg)or(p2 in msg)or(p3 in msg)or(p4 in msg)):
    print("This comment is a scam")

else:
    print("this comment is  not the spam")  
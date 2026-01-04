english=int(input("English Marks: "))
Science=int(input("Science Marks: "))
Maths=int(input("Maths Marks: "))

Total_percentage=(100*(english+Science+Maths)/300)

# print(Total_percentage)
if(Total_percentage>=40):
    print("You have passed with percentage of ",Total_percentage)

elif(Total_percentage<40):
    print("You have failled with percentage of: ",Total_percentage)
f=open("poem.txt")
contains=f.read()

if("David"in contains):
    print("The word david is in the contain")

else:
     print("The word david is not in the contain")

f.close()
def f_to_c(f):
    return 5*(f-32)/9

n=int(input("enter the number: "))
c=f_to_c(n)

print(f"{round(c,2)} degree")
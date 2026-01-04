def greatest(a,b,c):
    if(a>b and a>c):
        return a
    if(b>a and b>c):
        return b
    if(c>a and c>b):
        return c
    

g=greatest(1,3,4)
print(g)

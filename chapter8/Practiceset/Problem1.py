a=1

b=2
c=3
def graetest(a,b,c):
    if(a>b and a>c):
        return a 
    elif(b>a and b>c):
        return b
    elif(c>a and c>b):
        return c


print(graetest(a,b,c))
#NON DEFAULT PARAMETER
def AVG(a,b,c):
    avg=(a+b+c)/3
    print("avg is :",avg)

AVG(2,3,7)


#DEFALUT PARAMETERS

def sum(a,b=1):
    s=a+b
    print("sum is :",s)

sum(2)
sum(2,6)
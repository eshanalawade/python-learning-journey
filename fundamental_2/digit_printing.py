def digit(n):
    while n>0:
        digit=n%10
        print(digit)
        n=n//10

n=int(input("enter no:"))
digit(312)
       
print("using break")
i=1
while i<=10:
    if(i%6==0):
        break
    print(i)
    i+=1

print("using continue")
i=1
while i<=10:
    if(i%6==0):
        i+=1
        continue
    print(i)
    i+=1
#avg of no. in list
integers=[96,48,79,98,42]

sum=0

for val in integers:
    sum+=val
    avg=sum/len(integers)

print(avg)

#merging 2 list and sorting
list1=[1,2,7]
list2=[2,4,8]

list=list1 +list2
list.sort()
print(list)

#from given tuple creating odd and even tuple

tup=(1,2,3,4,5)
odd=()
even=()
for var in tup:
    if (var%2==0):
        even=even+(var,)
    else:
        odd=odd+(var,)

print(odd)
print(even)


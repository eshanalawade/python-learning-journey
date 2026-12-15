#tuple is immutable
tup=(1,2,2,"abc",39.30,2,4)

print(tup)
print(len(tup))
print(tup[2])

#sigle value tuple is created like this
tup1=("abc",)
print(tup1)
print(type(tup1))

#slicing( is same as list and string)
print(tup[2:])

#methods
#index=returns 1st occurence idx
print(tup.index(2))

#count=counts total occurence
print(tup.count(2))



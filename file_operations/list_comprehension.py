square=[]

for i in range(6):
    square.append(i*i)

print(square)

"""using list comprehension
list=[output iterable condition]

"""


sq=[i*i for i in range(6) if i%2!=0]
print(sq)

list=[-1,-3,3,5,-8]
list=[0 if val<0 else val for val in list]
print(list)

words=["hello","python","esha"]
words=[val.upper()for val in words] 
print(words)
print(words[2].upper())
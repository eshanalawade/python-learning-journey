"""

to open file:
f=(r"path","mode"),mode=>r,w

f=open(r"C:\Users\Esha\OneDrive\Desktop\python code\file_operations\sample.txt","w")

1)for reading: 


data = f.read()
print(data)

2)for reading line by line: 


data = f.readline()#to read line by line
print(data)

3)for writing (that will overwrite everything ): 


f.write("123")

4)closing is imp: 

f.close()"""
username=input("enter your username: ")
password=int(input("enter your password: "))

if(username=="admin" and password==123):
    print("successful")
else:
    if(username!="admin"):
      print("wrong username")
    else:
      print("wrong password")
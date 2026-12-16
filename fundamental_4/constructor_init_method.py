"""1)constructor is basically used for creation of object and in python we have speacial method name init used for object creation and initialize object.
   2)constructor are of 2 types-
       1.default=1 parameter->self
       2.parameterized =more than1...self,a,b,...
 """

class student:
   
    def __init__(self,name,gpa):#parameterized contructor
        self.name=name
        self.gpa=gpa

    """ def __init__(self):#default constructor
            print("hello")"""

    def get_gpa(self):
        return self.gpa

    
stu1=student("Esha",9.9)
print(stu1.name,stu1.gpa)


stu2=student("Atharva",8)
print(stu2.name,stu2.gpa)

print(stu1.get_gpa())

""""There are 2 types of attributes-
1)class attribute=>this attribute belongs to class and can be common between all objects.
2)instance attribute=>this attribute belongs to objects and are unique
instance always has higher priority"""

class student:
    college_name="ABC"#class attribute
    PI=3.1

    def __init__(self,name,gpa):
        self.name=name#object attribute
        self.gpa=gpa
        self.PI=3.14

stu1=student("Esha",9.9)

print(stu1.name)
print(stu1.PI)
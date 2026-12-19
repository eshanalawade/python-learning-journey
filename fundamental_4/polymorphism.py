"""polymorphism means different forms,functions having same names but has different implementations.
e.g is + operator usde fro addition as well as concatenation
There are 2 types:
1)Function overriding(inheritance):using same named function in parent class and then in child class
2)Duck Typing:two different classes but inside function work same therefore we gave them same names.

"""
#function overriding
class Employee():
    def designation(self):
        print("designation=Employee")

class Teacher(Employee):
    def designation(self):
        print("designation=Teacher")


t1=Teacher()
t1.designation()

#Duck typing
class Teacher():
    def designation(self):
        print("teacher")

class Accountant():
    def designation(self):
        print("Accountant")

acc1=Accountant()
acc1.designation()
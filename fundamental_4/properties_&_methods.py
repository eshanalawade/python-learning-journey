"""4 pillars of oops:
encapsulation:1]wrapping up of data and its properties in single unit.
2]Data hiding(differnt type of attribute):
  1.public=>inside and outside class
  2.private=>inside  class
  (we can give access to this outside class using getter and setter)
  3.protected=>inside and sub-classes



abstraction :hiding unnessary details from users and showing only relevant
inheritance:transferring properties of parent classes to thier childrens
polymorphism:same function or operator are used in multiple ways by changing its form 


whenever we are defining class we define 2 things:-
1)properties/attributes
2)behaviours/methods/functions

"""

class student:#class creation
    subject="python" #class attributes
    college="ABC"
    year="4th year"
    def cgpa(self):#class method
        print("in processes!")

stu1=student()#object1 creation
print(stu1.subject,stu1.college,stu1.year)
stu1.cgpa()

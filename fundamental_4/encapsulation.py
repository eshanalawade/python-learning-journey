"""4 pillars of oops:
encapsulation:1]wrapping up of data and its properties in single unit.
2]Data hiding(differnt type of attribute):
  1.public=>inside and outside class
  2.private=>inside  class
  (we can give access to this outside class using getter and setter)
  3.protected=>inside and sub-classes



abstraction :hiding unnessary details from users and showing only relevant
inheritance:transferring properties of parent classes to thier childrens
polymorphism:same function or operator are used in multiple ways by changing its form """

class bank:
    def __init__(self,name,age,balance):
        self.name=name #public
        self._age=age #protected
        self.__balance=balance #private


    def get_balance(self):#getter
            return self.__balance

    def set_balance(self,newbalance):#setter
            self.__balance = newbalance
        

acc1=bank("esha",23,10000000000)
print(acc1.name,acc1._age)

acc1.set_balance(2000000000)
print(acc1.name,acc1.get_balance())

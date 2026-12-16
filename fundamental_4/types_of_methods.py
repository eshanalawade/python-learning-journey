"""Different types of method--
1)instance:=>1]1st parameter is complusary parameter that is self.
            2]can access class and instance attributes"""


class  bank:
    loan="car_loan"
    def __init__(self,age,profession):
        self.age="age"
        self.profession="profession"
    def get_info(self):#instance method
        print(f"customer of{self.age}  with {self.profession} of wants  {self.loan}")

    @classmethod
    def loan_type(cls):#class method
        print(f"customer take{cls.loan}")

    @staticmethod
    def background(kids,color):
        print(f"customer is {color} and has {kids} childs ")


cust1=bank(45,"teacher")
cust1.get_info()
cust1.loan_type()
cust1.background(2,"dark")






"""2)class:1] 1st parameter is "cls".
           2]can only access class attributes and not instance attribute.
           3]decorator @classmethod is used"""







"""
3)static:1]no compulsary parameter.
         2]cannot access both instance ans class attributes.
         3]@static method is used """
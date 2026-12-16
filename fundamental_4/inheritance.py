#single level inheritance


class Employee:#parent class
    start_time="10pm"
    end_time="6pm"

class Teacher(Employee):#derived class
    def __init__(self,subject):
        self.subject=subject


t1=Teacher("Math")
print(t1.subject,t1.start_time,t1.end_time)
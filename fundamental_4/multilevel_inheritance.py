
"""multilevel inheritance
# ┌────────────────────────────┐
# │  employee                  │
# └────────────|───────────────┘
# ┌────────────|───────────────┐
# │  admin staff               │
# └─────────────|──────────────┘
# ┌─────────────|──────────────┐
# │  account                   │
# └────────────────────────────┘



"""



class Employee:
   start_time="10pm"
   end_time="6pm"

class adminstaff(Employee):
   def __init__(self,role):
      self.role=role

class account(adminstaff):
   def __init__(self, salary,role):
      super().__init__(role)
      self.salary=salary


acc1=account(25_000,"CA")
print(acc1.salary,acc1.role,acc1.start_time,acc1.end_time)



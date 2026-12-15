"""Given a list of tuples with info(name, subject):

· list all unique course

. list students enrolled in English

· create dictionary (student, set of courses)"""

info = [
        ("Alice", "Math"),
        ("Bob", "Science"),
        ("Alice", "Science"),
        ("Charlie", "Math"),
        ("Bob", "Math"),
        ("Alice", "English"),
        ("Charlie", "English")
    
]
#part1
unique_course=set()
for tup in info:
    unique_course.add(tup[1])#course
print(unique_course)

#part2 

for name,course in info:
    if(course=="English"):
     print(name)


#part3
dict={}
for name,course in info:
   if (dict.get(name)==None):
      dict.update({name:set()})
      dict[name].add(course)
   else:
       dict[name].add(course)

print(dict)
      
      

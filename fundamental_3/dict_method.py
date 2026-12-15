info={
    "name":"Esha",
    "cgpa":8.35,
    "subjects":["maths","english"],
    3.14:"PI"
}
#methods in Dictionary
print(info.keys())
print(info.values())
print(info.items())
print(info.get("cgpa"))
#if keys doesnot exist it gives none
print(info.get("gpa"))

info.update({
    "city" : "Pune"
})
print(info)
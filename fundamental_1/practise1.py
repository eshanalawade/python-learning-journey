"""Q1. Write a program that asks the user for their name and age, then prints a
sentence like:

Hello Shradha, you are 21 years old!"""

name=input("enter your name:  ")
age=int(input("enter your age: "))

print("Hello", name, ",you are", age,"years old!")

"""Q2. Take two numbers as input from the user and print their sum, difference,
product, and quotient."""

a=int(input("enter a: "))
b=int(input("enter b: "))
sum=a+b
diff=a-b
prod=a*b
quot=a//b

print("sum is: ",sum)
print("difference is: ",diff)
print("product is: ",prod)
print("quotient is: ",quot)


"""Q3. Write a program to swap values of two numbers entered by the user."""

a=int(input("enter a:"))
b=int(input("enter b:"))

temp=a
a=b
b=temp

print("After swapping: a=",a,"b=",b)

"""Q4. Take the radius (r) as user input and print the area.
Area=T* ~2

Use the formula:

(value of Tt = 3.14)"""


r=int(input("enter radius: "))
Area=3.14*r*r

print("Area is: ",Area)
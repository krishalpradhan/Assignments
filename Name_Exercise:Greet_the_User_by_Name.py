# Name Exercise: Greet the User by Name

first_name = input("Please enter your first name: ") #Input first name
last_name = input("Please enter your last name: ")  #Input last name

def greet(name):    #Function for name
    print(name)

name = f"{first_name} {last_name}" #Name Combine

print(name.find(" ", 1))    #Find Space
print(name.split(' '))  #Seperate Names
print(name.capitalize())    #Capitalize

a = "Hi, {name}"
print(a.format(name=name))  #Print Name

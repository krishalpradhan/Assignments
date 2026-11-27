first_name = input("Please enter your first name: ")
last_name = input("Please enter your last name: ")

def greet(name):
    print(name)

name = f"{first_name} {last_name}"

print(name.find(" ", 1))
print(name.split(' '))
print(name.capitalize())

a = "Hi, {name}"
print(a.format(name=name))

#A function is a set of instructions that Python can run
# print("Hello, Lan!")
# print("Welcome to class!")

def say_hello(name = "No Name"):
    print(f"Hello, {name}!")
    print("Welcome to class!")

# say_hello(input("Enter a name: "))
# say_hello("Sez")
# say_hello("Nos")

# username = input("Enter a name: ")
# say_hello(username)


def area(length =2, breadth=0):
    print(f"The area for {length} and {breadth} is {length * breadth}")

area(5.23455,8)

say_hello()

area(breadth=12)


def introduce(name, age):
    print(f"{name} is {age} years old")
    print(message)

introduce("Toni", 17)
introduce(age=17,name="Toni")

def show_message():
    message = "Hello everyone"
    print(message)

show_message()

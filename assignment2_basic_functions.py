# Instructions
# Create a file called assignment2_basic_functions.py and complete the following tasks:

# 1 Simple Functions

# Create a function that greets a person by name
# Create a function that calculates the area of a rectangle
# Create a function that converts Celsius to Fahrenheit

# 2 Functions with Default Parameters

# Create a function that introduces a person with optional title
# Create a function that calculates compound interest with default values
# Create a function that formats a phone number with optional country code

# 3 Return Values

# Create a function that returns both quotient and remainder of division
# Create a function that returns multiple statistics about a number list
# Create a function that validates and returns formatted user input


def say_hello(name):
    print(f"Hello {name}!")

say_hello("Jon")


def area_rec(width, height):
    print(f"Area of rectangle with width of {width} and height of {height} is: {width * height}")

area_rec(56,45)


def celsius_fahrenheit(celsius=0):
    fahrenheit = (celsius * 9/5) + 32
    print(f"{celsius}°C converted to Fahrenheit is: {fahrenheit}°F")

celsius_fahrenheit(32)


def introduction(name, title="Mr."):
    print(f"Hello {title} {name}")

introduction("Samuel")
introduction("Samuel", "Dr.")


#Compound Interest
def compound_interest(principal=1, rate=0.1, years=1, compounding_period=1):
    compound_interest = round(principal * ((1 + rate/compounding_period)**(years * compounding_period)),2)
    return (f"Interest = {compound_interest}")

print(compound_interest(1000))


def format_phone_number(number, country_code=1):
    return (f"Phone number is: +{country_code} {number}")

print(format_phone_number(8034021026, +234))


def quot_remainder(number, divisor=1):
    quotient = number // divisor
    remainder = number % divisor
    return f"If Number is + {number} + and Divisor is + {divisor} +; Quotient is :{quotient}, Remainder is: {remainder}"

print(quot_remainder(20,5))


def list_statistics(numbers):
    if not numbers:
        return "sum: 0, average: 0, count: 0"
    total = sum(numbers)
    count = len(numbers)
    average = total/count
    # max = max(numbers)
    return f"sum: {total}, average: {average}, count: {count}"

print(list_statistics([2,56,85,1,0,99]))


def validate_user_input(name, age):
    name = name.strip().title() # strip is like TRIM in Excel, title is like PROPER in Excel
    try:
        age = int(age)
        if age < 0:
            raise ValueError("Age can't be negative")
    except ValueError:
        return None
    return f"User: {name}, Age: {age}"

print(validate_user_input("    Lan   ", 23))



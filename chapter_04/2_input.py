"""
For taking input, we use her input() function which return string always. SO we need to typecast it.
"""

first_name = input("Enter your first name: ")
middle_name = input("Enter your middle name: ")
last_name = input("Enter your last name: ")
age = int(input("Enter your age: "))

print(f"Full name: {first_name} {middle_name} {last_name} and age: {age}")
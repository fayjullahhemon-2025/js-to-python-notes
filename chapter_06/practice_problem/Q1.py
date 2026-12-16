# Q1
# Accept two numbers and print the greatest between them.
# Input: 14, 7
# Output: 14 is greater

a = int(input("Enter first number: "))
b = int(input("Enter second number: "))

if a>b:
    print(f"{a} is greater than {b}")
else: 
    print(f"{b} is greater than {a}")
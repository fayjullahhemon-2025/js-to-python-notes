# Q14
# Separate each digit of a number and print on a new line.
# Input: 1234
# 4 → 3 → 2 → 1

number = int(input("Enter the string: "))

while(number>0):
    print(number%10)
    number = number//10


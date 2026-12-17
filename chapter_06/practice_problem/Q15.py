# Q15
# Accept a number and print its reverse.
# Input: 12345
# 54321

number = int(input("Enter your number: "))
reversed_number=''

while number>0:
    reversed_number += str(number%10)
    number = number//10

print(int(reversed_number))
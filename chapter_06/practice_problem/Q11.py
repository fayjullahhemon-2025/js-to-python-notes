# Q11
# Reverse a string without using built-in functions.
# Input: "Python"
# nohtyP

str = input("Enter the string: ")
reversed_str = ''
for i in range(len(str),0,-1):
    reversed_str+=str[i-1]
print(reversed_str)
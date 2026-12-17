# Q12
# Check if a string is a palindrome.
# Input: "racecar"
# Palindrome ✅
# Input: "hello"
# Not a palindrome ❌

str = input("Enter the string: ")
reversed_str = str[::-1]
flag=0
for i in range(len(str)):
    if str[i]==reversed_str[i]:
        flag+=1
    else:
        break 
if flag== len(str):
    print("Palindrom ✅")
else:
    print("Not a palindrome ❌")
    
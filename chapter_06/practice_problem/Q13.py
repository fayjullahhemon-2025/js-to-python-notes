# Q13
# Count letters, digits, and special symbols in a string.
# Input: "P@#yn26at^&i5ve"
# Chars=8, Digits=3, Symbols=4

str = input("Enter the string: ")
digits=0
chars=0
symbols=0

for i in str:
    if ord(i) in range(48,58):
        digits+=1
    elif ord(i) in range(65,91) or ord(i) in range(97,123):
        chars+=1
    else:
        symbols+=1
print(f"Chars={chars}, Digits={digits}, Symbols={symbols}")
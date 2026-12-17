# Q10
# Check if a number is prime.
# Input: 17
# 17 is Prime ✅
# Input: 9
# 9 is NOT Prime ❌

number = int(input('Enter the number: '))
flag=0
for i in range(2,number):
    
    if number%i==0:
        flag+=1
        break
    else:
        continue
if number == 1:
    print(f"{number} is not a prime")
elif flag==0:
    print(f"{number} is a prime")
else:
    print(f"{number} is not a prime")
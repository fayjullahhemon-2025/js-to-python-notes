# Q9
# Check if a number is perfect (sum of factors = the number itself).
# Input: 6
# 6 is a Perfect Number ✅ (1+2+3=6)

number = int(input('Enter the number: '))
sum=0
for i in range(1,number+1):
    if number%i==0:
        if i!=number:
            sum+=i 
            print(i)
    else:
        continue

if sum==number:
    print(f"{number} is a Perfect Number")
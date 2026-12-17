# Q8
# Print all factors of a number.
# Input: 12
# 1 2 3 4 6 12

number = int(input("Enter the number: "))
for i in range(1,number+1):
    if number%i==0:
        print(i)
    else:
        continue


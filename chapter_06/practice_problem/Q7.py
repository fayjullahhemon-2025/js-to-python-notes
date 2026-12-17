# Q7
# Print sum of all even and odd numbers in a range separately.
# Input: 1 to 10
# Even sum = 30, Odd sum = 25

num1 = int(input("Enter first number: "))
num2 = int(input("Enter second number: "))
even_sum=0
odd_sum=0
for i in range(num1,num2+1):
    if(i%2==0):
        even_sum+=i
    else:
        odd_sum+=i
print(f"Even sum = {even_sum}")
print(f"Odd sum = {odd_sum}")
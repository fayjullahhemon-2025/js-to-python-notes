# Q5
# Accept a year and check if it is a leap year.
# Input: 2024
# Output: 2024 is a leap year ✅
year = int(input("Enter the year: "))
is_leap = (year %4 ==0 and year %100 !=0) or year % 400 ==0 
if is_leap:
    print(f"{year} is leap year")
else:
    print(f"{year} is not leap year")
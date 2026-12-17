# Q4
# Print the multiplication table of a number.
# Input: 5
# 5×1=5, 5×2=10 … 5×10=50

input = int(input("Input: "))
for i in range(1,11,1):
    print(f"""{input}x{i}={input*i}""")
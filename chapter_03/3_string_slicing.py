"""
In python, for slicing string, we use str[start,end,step] where start is starting index of sliced string, end is ending index of sliced string and step means the jump step of iteration while slicing.

"""

name = "MD Fayjullah Haque Emon"
print("First Name: ", name[:12]) #MD Fayjullah
print("Middle Name: ",name[13:18]) #Haque
print("Last Name:",name[19:]) #Emon

print("Even indexed", name[0::2]) #Even indexed M ajla au mn

"""
Reverse a string
"""

print("Reversed Name: ", name[::-1])
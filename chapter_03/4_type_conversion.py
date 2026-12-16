"""
In python, there are two types of type convertion. 1.Explicit and 2.Implicit

"""
#Explicit
print(int("42") )       # 42
print(float("3.14"))      # ValueError (use float("3.14") first)
print(str(123))         # "123"
print(bool(""))         # False
print(bool([]))         # False (empty collections are falsy in Python)
print(int(3.1416)) #3

#Implicit
# print("5" + 2 )      # TypeError: can only concatenate str (not "int") to str
# print("5" - 2)       # TypeError: unsupported operand type(s) for -: 'str' and 'int'
print(True + 1)      # 2 (bool is a subclass of int in Python, so True == 1)
print(1 + 2.5)       # 3.5 (int widens to float in numeric arithmetic)
print("5"*3) #555
print(5/2) #2.5
print(5//2) #2.5



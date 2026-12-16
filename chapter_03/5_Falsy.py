"""
In python, there are 10 falsy value

False, 0,0.0,0j,"",[],{},set(),(),None

"""

print(bool(0))
print(bool(0.0))
print(bool(0j))
print(bool(""))
print(bool([])) #unlike js
print(bool({})) #unlike js
print(bool(()))
print(bool(set()))
print(bool(None))
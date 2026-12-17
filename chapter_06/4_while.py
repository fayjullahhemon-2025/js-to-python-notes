# The while loop keeps running as long as a condition is True. We use it when we don't know how many times I'll need to repeat.

"""
    while condition:
        statements

    Always make sure your condition will eventually become False — otherwise your program runs forever!
💡
    While loops also support break,continue, and else exactly like for loop
"""

count = 1
while count<5:
    print("Hello world")
    count+=1

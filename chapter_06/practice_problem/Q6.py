# Q6 — Temperature Ladder
# Accept temperature in °C and print a description.
# Input: -5
# Freezing Cold 🥶
# Input: 25
# Pleasant 😊
# Input: 45
# Very Hot 🔥

temp = int(input("Enter temperature in °C: "))

if temp<=0:
    print("Freezing Cold 🥶")
elif temp>0 and temp<=30:
    print("Pleasant 😊")
else:
    print("Very Hot 🔥")

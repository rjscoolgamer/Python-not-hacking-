temp = input("Enter a temperature: ")
temp = float(temp)
if temp > 17:
    print("It's warm outside, light clothing is recommended.")
elif temp > 10 and temp < 17:
    print("It's cool outside, consider wearing a sweater.")
else:
    print("It's freezing outside, make sure to bundle up and wear warm clothing, or consider staying indoors.")

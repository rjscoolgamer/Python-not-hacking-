bday1 = str("9th January")
bday2 = str("15th March")
bday3 = str("22nd July")
bday4 = str("30th October")
bday5 = str("5th December")

#Making a list of birthdays
bday_list = [bday1, bday2, bday3, bday4, bday5]

print(bday_list)

#Asking one more friend to input their birthday
new_bday = str(input("Please enter your birthday: "))

#Printing the new list of birthdays
new_bday_list = bday_list + [new_bday]
print("The new list of birthdays is: ")
print(new_bday_list)
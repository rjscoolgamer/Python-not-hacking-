#Taking total amount as input from th user.
Amount = int(input("Please enter withdrawal amount: "))

#Calculating the number of notes of diffrent denominations.
note1 = Amount // 100
note2 = Amount % 100 // 50 
note3 = Amount % 100 % 50 // 20

print("Notes of $100: " , note1)
print("Notes of $50: " , note2)
print("Notes of $20: " , note3)


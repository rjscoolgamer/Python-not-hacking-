medical_cause = input("Do you have a medical cause? (yes/no): ")
if medical_cause == "yes":
    print("Allowed. Please proceed.")
else:
    attendance = int(input("Enter the attendance of the student: "))

    if attendance >= 75:
        print("Allowed. Please proceed.")
    else:
        print("You are not allowed in.")
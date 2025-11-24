medical_cause = input("Do you have a medical cause Y or N")
attendance = int(input("enter the attendance:"))
if medical_cause == 'Y':
    print("you are allowed")
else:
    if attendance  >= 75:
        print("allowed")
    else:
        print("not allowed")
        
medical_cause= input("Do you have a medical cause? Y/N : ").strip().upper()


if medical_cause =='Y':
    print("You are allowed")
else:
    atten=int("Enter the attendance of the student: ")

    if atten>75:
        print("You are allowed")

    else:
        print("you are not allowed")
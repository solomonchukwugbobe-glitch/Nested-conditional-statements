medical_cause = input("Did yiu have a medical cause? (Y/N):").strip().upper()

if medical_cause == 'Y':
    print("You are allowed")
else:
    atten = input(input("Enter attendance of the student: "))

    if atten >= 75:
        print("Allowed")
    else:
        print("Not allowed")